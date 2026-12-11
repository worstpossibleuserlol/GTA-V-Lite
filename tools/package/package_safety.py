#!/usr/bin/env python3
"""Read-only package safety, manifest diff, staging-space, and ZIP catalog helpers."""
from __future__ import annotations

import argparse
import json
import math
import unicodedata
import zipfile
from pathlib import Path, PurePosixPath
from typing import Any


def validate_relative_paths(paths: list[str]) -> list[dict[str, str]]:
    """Reject absolute, traversal, backslash, empty, and duplicate archive paths."""
    problems: list[dict[str, str]] = []
    seen: set[str] = set()
    for raw in paths:
        if not isinstance(raw, str) or not raw or "\\" in raw:
            problems.append({"path": str(raw), "reason": "empty or backslash path"})
            continue
        path = PurePosixPath(raw)
        if path.is_absolute() or raw.startswith("/") or any(part in {"", ".", ".."} for part in raw.split("/")):
            problems.append({"path": raw, "reason": "absolute or non-normalized path"})
            continue
        if ":" in path.parts[0]:
            problems.append({"path": raw, "reason": "drive-qualified path"})
            continue
        key = unicodedata.normalize("NFC", path.as_posix()).casefold()
        if key in seen:
            problems.append({"path": raw, "reason": "duplicate normalized path"})
        else:
            seen.add(key)
    return problems


def compare_manifests(before: dict[str, Any], after: dict[str, Any]) -> dict[str, Any]:
    for label, manifest in (("before", before), ("after", after)):
        if manifest.get("schema_version") != 1 or manifest.get("algorithm") != "sha256":
            raise ValueError(f"{label} manifest must use schema_version=1 and sha256")
        rows = manifest.get("files")
        if not isinstance(rows, list):
            raise ValueError(f"{label} manifest files must be an array")
    def indexed(manifest: dict[str, Any]) -> dict[str, tuple[int, str]]:
        result: dict[str, tuple[int, str]] = {}
        for row in manifest["files"]:
            if not isinstance(row, dict) or not isinstance(row.get("path"), str):
                raise ValueError("invalid manifest entry")
            path = row["path"]
            if validate_relative_paths([path]):
                raise ValueError(f"unsafe or duplicate path: {path!r}")
            size, digest = row.get("size_bytes"), row.get("sha256")
            if not isinstance(size, int) or isinstance(size, bool) or size < 0:
                raise ValueError(f"invalid size for {path!r}")
            if not isinstance(digest, str) or len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest.lower()):
                raise ValueError(f"invalid SHA-256 for {path!r}")
            if path in result:
                raise ValueError(f"duplicate manifest path: {path!r}")
            result[path] = (size, digest.lower())
        return result
    left, right = indexed(before), indexed(after)
    added = sorted(set(right) - set(left))
    removed = sorted(set(left) - set(right))
    changed = sorted(path for path in set(left) & set(right) if left[path] != right[path])
    return {
        "schema_version": 1, "added": added, "removed": removed, "changed": changed,
        "unchanged_count": len(set(left) & set(right)) - len(changed),
        "before_file_count": len(left), "after_file_count": len(right),
    }


def estimate_staging_space(package_bytes: int, free_bytes: int, *,
                           staging_multiplier: float = 1.0,
                           reserve_bytes: int = 2_000_000_000) -> dict[str, Any]:
    for name, value in (("package_bytes", package_bytes), ("free_bytes", free_bytes), ("reserve_bytes", reserve_bytes)):
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            raise ValueError(f"{name} must be a non-negative integer")
    if not math.isfinite(staging_multiplier) or staging_multiplier < 1:
        raise ValueError("staging_multiplier must be finite and at least 1.0")
    staging_bytes = math.ceil(package_bytes * staging_multiplier)
    required_bytes = staging_bytes + reserve_bytes
    return {
        "package_bytes": package_bytes, "staging_bytes_estimate": staging_bytes,
        "reserve_bytes": reserve_bytes, "required_free_bytes": required_bytes,
        "free_bytes": free_bytes, "additional_bytes_needed": max(0, required_bytes - free_bytes),
        "enough_space": free_bytes >= required_bytes,
        "note": "Estimate only; Android filesystem overhead, other apps, and runtime caches can change actual needs.",
    }


def find_normalized_collisions(paths: list[str]) -> list[list[str]]:
    groups: dict[str, list[str]] = {}
    for raw in paths:
        if not isinstance(raw, str):
            continue
        normalized = unicodedata.normalize("NFC", raw).casefold()
        groups.setdefault(normalized, []).append(raw)
    return [sorted(values) for values in groups.values() if len(values) > 1]


def inspect_zip_catalog(path: Path, *, max_total_bytes: int = 24_000_000_000,
                        max_entry_bytes: int = 8_000_000_000,
                        max_compression_ratio: float = 200.0) -> dict[str, Any]:
    """Inspect ZIP metadata only. Never extracts or executes archive content."""
    if max_total_bytes <= 0 or max_entry_bytes <= 0 or max_compression_ratio < 1:
        raise ValueError("ZIP limits must be positive and compression ratio at least 1")
    with zipfile.ZipFile(path, "r") as archive:
        infos = archive.infolist()
        names = [info.filename for info in infos if not info.is_dir()]
        unsafe_paths = validate_relative_paths(names)
        collisions = find_normalized_collisions(names)
        total_uncompressed = sum(info.file_size for info in infos if not info.is_dir())
        total_compressed = sum(info.compress_size for info in infos if not info.is_dir())
        large_entries = [info.filename for info in infos if not info.is_dir() and info.file_size > max_entry_bytes]
        high_ratio = []
        encrypted = []
        for info in infos:
            if info.is_dir():
                continue
            ratio = info.file_size / max(1, info.compress_size)
            if ratio > max_compression_ratio:
                high_ratio.append(info.filename)
            if info.flag_bits & 0x1:
                encrypted.append(info.filename)
        issues = []
        if unsafe_paths: issues.append("unsafe_paths")
        if collisions: issues.append("normalized_name_collisions")
        if large_entries: issues.append("entry_size_limit_exceeded")
        if total_uncompressed > max_total_bytes: issues.append("total_size_limit_exceeded")
        if high_ratio: issues.append("suspicious_compression_ratio")
        if encrypted: issues.append("encrypted_entries")
        return {
            "schema_version": 1, "read_only": True, "file_count": len(names),
            "total_uncompressed_bytes": total_uncompressed, "total_compressed_bytes": total_compressed,
            "unsafe_paths": unsafe_paths, "normalized_name_collisions": collisions,
            "oversized_entries": large_entries, "high_compression_ratio_entries": high_ratio,
            "encrypted_entries": encrypted, "issues": issues,
            "status": "review_required" if issues else "catalog_clean",
            "note": "ZIP metadata only. No files were extracted; a clean catalog does not establish game-data correctness.",
        }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    diff = sub.add_parser("diff-manifests")
    diff.add_argument("before", type=Path); diff.add_argument("after", type=Path)
    space = sub.add_parser("space")
    space.add_argument("package_bytes", type=int); space.add_argument("free_bytes", type=int)
    space.add_argument("--multiplier", type=float, default=1.0)
    space.add_argument("--reserve-bytes", type=int, default=2_000_000_000)
    catalog = sub.add_parser("zip-catalog")
    catalog.add_argument("archive", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "diff-manifests":
            result = compare_manifests(json.loads(args.before.read_text()), json.loads(args.after.read_text()))
        elif args.command == "space":
            result = estimate_staging_space(args.package_bytes, args.free_bytes,
                                            staging_multiplier=args.multiplier, reserve_bytes=args.reserve_bytes)
        else:
            result = inspect_zip_catalog(args.archive)
    except (OSError, ValueError, json.JSONDecodeError, zipfile.BadZipFile) as exc:
        parser.exit(2, f"error: {exc}\n")
    print(json.dumps(result, indent=2))
    return 1 if result.get("status") == "review_required" else 0


if __name__ == "__main__":
    raise SystemExit(main())
