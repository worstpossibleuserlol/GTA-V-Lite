#!/usr/bin/env python3
"""Read-only APK structure, ABI, ELF, archive-safety, and checksum audit."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path, PurePosixPath
from typing import Any

KNOWN_ABIS = {"arm64-v8a", "armeabi-v7a", "x86", "x86_64"}
DEX_NAME = re.compile(r"^classes(?:[2-9][0-9]*)?\.dex$")


def inspect_elf_header(data: bytes) -> dict[str, Any]:
    if len(data) < 20 or data[:4] != b"\x7fELF":
        return {"valid_elf": False, "reason": "missing or truncated ELF header"}
    elf_class, endian = data[4], data[5]
    if endian == 1:
        machine = int.from_bytes(data[18:20], "little")
    elif endian == 2:
        machine = int.from_bytes(data[18:20], "big")
    else:
        return {"valid_elf": False, "reason": "invalid ELF byte order"}
    return {
        "valid_elf": elf_class in {1, 2},
        "elf_class_bits": 32 if elf_class == 1 else 64 if elf_class == 2 else None,
        "byte_order": "little" if endian == 1 else "big",
        "machine": machine,
        "is_aarch64": elf_class == 2 and endian == 1 and machine == 183,
    }


def _safe_member(name: str) -> bool:
    normalized = name.replace("\\", "/")
    path = PurePosixPath(normalized)
    return bool(normalized) and not path.is_absolute() and not normalized.startswith("/") and ".." not in path.parts and ":" not in path.parts[0]


def audit_apk(path: Path, *, expected_abi: str = "arm64-v8a",
              max_uncompressed_bytes: int = 8_000_000_000,
              max_compression_ratio: float = 200.0) -> dict[str, Any]:
    if expected_abi not in KNOWN_ABIS:
        raise ValueError(f"unsupported expected ABI: {expected_abi}")
    if max_uncompressed_bytes <= 0 or max_compression_ratio < 1:
        raise ValueError("archive limits must be positive")
    with zipfile.ZipFile(path, "r") as archive:
        infos = archive.infolist()
        names = [item.filename for item in infos]
        duplicates = sorted({name for name in names if names.count(name) > 1})
        unsafe = sorted(name for name in names if not _safe_member(name))
        required = {
            "AndroidManifest.xml": "AndroidManifest.xml" in names,
            "classes.dex": any(DEX_NAME.match(PurePosixPath(name).name) for name in names),
        }
        total_size = sum(item.file_size for item in infos)
        large = [item.filename for item in infos if item.file_size > max_uncompressed_bytes]
        high_ratio = [
            item.filename for item in infos
            if item.file_size / max(1, item.compress_size) > max_compression_ratio
        ]
        native = [item for item in infos if item.filename.startswith("lib/") and item.filename.endswith(".so")]
        abi_inventory: dict[str, list[str]] = {}
        elf_checks: list[dict[str, Any]] = []
        for item in native:
            parts = PurePosixPath(item.filename).parts
            if len(parts) >= 3:
                abi_inventory.setdefault(parts[1], []).append(item.filename)
                with archive.open(item) as stream:
                    ident = inspect_elf_header(stream.read(64))
                elf_checks.append({"path": item.filename, **ident})
        unknown_abis = sorted(set(abi_inventory) - KNOWN_ABIS)
        wrong_abi = sorted(name for abi, files in abi_inventory.items() if abi != expected_abi for name in files)
        invalid_elf = sorted(item["path"] for item in elf_checks if not item.get("valid_elf"))
        non_arm64 = sorted(item["path"] for item in elf_checks if item.get("valid_elf") and expected_abi == "arm64-v8a" and not item.get("is_aarch64"))
        issues = []
        if not required["AndroidManifest.xml"]: issues.append("missing_android_manifest")
        if not required["classes.dex"]: issues.append("missing_dex")
        if unsafe: issues.append("unsafe_archive_paths")
        if duplicates: issues.append("duplicate_archive_entries")
        if total_size > max_uncompressed_bytes: issues.append("apk_expanded_size_limit_exceeded")
        if large: issues.append("oversized_entry")
        if high_ratio: issues.append("suspicious_compression_ratio")
        if unknown_abis: issues.append("unknown_native_abi")
        if wrong_abi: issues.append("unexpected_native_abi")
        if invalid_elf: issues.append("invalid_native_elf")
        if non_arm64: issues.append("native_elf_not_arm64")
        return {
            "schema_version": 1, "apk": path.name, "read_only": True,
            "archive_entry_count": len(infos), "expanded_bytes": total_size,
            "required_entries": required, "native_library_count": len(native),
            "native_abis": {key: sorted(value) for key, value in sorted(abi_inventory.items())},
            "unknown_abis": unknown_abis, "unexpected_abi_libraries": wrong_abi,
            "elf_checks": elf_checks, "invalid_elf": invalid_elf, "non_arm64_elf": non_arm64,
            "unsafe_paths": unsafe, "duplicate_entries": duplicates, "oversized_entries": large,
            "high_compression_ratio_entries": high_ratio, "issues": issues,
            "status": "review_required" if issues else "archive_structure_clean",
            "note": "Archive inspection is not Android installation, signature, 16 KB page-alignment, or runtime verification.",
        }


def verify_artifact_manifest(path: Path, manifest: dict[str, Any]) -> dict[str, Any]:
    expected_size = manifest.get("size_bytes")
    expected_hash = manifest.get("sha256")
    if not isinstance(expected_size, int) or isinstance(expected_size, bool) or expected_size < 0:
        raise ValueError("manifest size_bytes must be a non-negative integer")
    if not isinstance(expected_hash, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", expected_hash):
        raise ValueError("manifest sha256 must be 64 hexadecimal characters")
    digest = hashlib.sha256()
    actual_size = 0
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            actual_size += len(chunk)
            digest.update(chunk)
    actual_hash = digest.hexdigest()
    return {
        "valid": actual_size == expected_size and actual_hash.lower() == expected_hash.lower(),
        "expected_size_bytes": expected_size, "actual_size_bytes": actual_size,
        "size_matches": actual_size == expected_size,
        "hash_matches": actual_hash.lower() == expected_hash.lower(),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    audit = sub.add_parser("audit"); audit.add_argument("apk", type=Path); audit.add_argument("--abi", default="arm64-v8a")
    verify = sub.add_parser("verify-checksum"); verify.add_argument("file", type=Path); verify.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        result = audit_apk(args.apk, expected_abi=args.abi) if args.command == "audit" else verify_artifact_manifest(
            args.file, json.loads(args.manifest.read_text(encoding="utf-8")))
    except (OSError, ValueError, zipfile.BadZipFile, json.JSONDecodeError) as exc:
        parser.exit(2, f"error: {exc}\n")
    print(json.dumps(result, indent=2))
    return 1 if result.get("status") == "review_required" or result.get("valid") is False else 0


if __name__ == "__main__":
    raise SystemExit(main())
