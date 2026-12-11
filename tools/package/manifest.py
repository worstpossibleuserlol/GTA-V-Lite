#!/usr/bin/env python3
"""Build and verify a local SHA-256 manifest for a folder without modifying it.

The JSON manifest contains relative file paths and hashes. Keep reports for
proprietary game data private; do not commit them to a public repository.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
from typing import Any


def digest_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


def _walk_files(root: Path, exclude: Path | None = None) -> tuple[list[dict[str, Any]], list[str]]:
    entries: list[dict[str, Any]] = []
    errors: list[str] = []
    for current, dirs, names in os.walk(root, topdown=True, followlinks=False):
        base = Path(current)
        kept_dirs = []
        for name in dirs:
            item = base / name
            if item.is_symlink():
                errors.append(f"symlink directory skipped: {item.relative_to(root).as_posix()}")
            else:
                kept_dirs.append(name)
        dirs[:] = kept_dirs
        for name in names:
            item = base / name
            if exclude is not None and item.resolve(strict=False) == exclude:
                continue
            relative = item.relative_to(root).as_posix()
            try:
                if item.is_symlink():
                    errors.append(f"symlink file skipped: {relative}")
                    continue
                if not item.is_file():
                    continue
                stat = item.stat()
                entries.append({
                    "path": relative,
                    "size_bytes": stat.st_size,
                    "sha256": digest_file(item),
                })
            except OSError as exc:
                errors.append(f"cannot read {relative}: {exc}")
    entries.sort(key=lambda row: row["path"])
    return entries, errors


def build_manifest(root: Path, exclude: Path | None = None) -> dict[str, Any]:
    root = root.expanduser().resolve(strict=True)
    if not root.is_dir():
        raise ValueError(f"not a directory: {root}")
    entries, errors = _walk_files(root, exclude)
    total = sum(entry["size_bytes"] for entry in entries)
    return {
        "schema_version": 1,
        "algorithm": "sha256",
        "root_label": root.name,
        "file_count": len(entries),
        "total_bytes": total,
        "total_gb_decimal": round(total / 1_000_000_000, 6),
        "files": entries,
        "errors": errors,
        "read_only": True,
    }


def verify_manifest(root: Path, manifest: dict[str, Any]) -> dict[str, Any]:
    root = root.expanduser().resolve(strict=True)
    if not root.is_dir():
        raise ValueError(f"not a directory: {root}")
    if manifest.get("schema_version") != 1 or manifest.get("algorithm") != "sha256":
        raise ValueError("unsupported manifest schema or hash algorithm")
    rows = manifest.get("files")
    if not isinstance(rows, list):
        raise ValueError("manifest files must be an array")

    expected: dict[str, dict[str, Any]] = {}
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("path"), str):
            raise ValueError("invalid manifest file entry")
        relative = PurePosixPath(row["path"])
        if relative.is_absolute() or ".." in relative.parts or not relative.parts:
            raise ValueError(f"unsafe relative path in manifest: {row['path']!r}")
        key = relative.as_posix()
        if key in expected:
            raise ValueError(f"duplicate manifest path: {key}")
        if not isinstance(row.get("size_bytes"), int) or row["size_bytes"] < 0:
            raise ValueError(f"invalid size for {key}")
        if not isinstance(row.get("sha256"), str) or len(row["sha256"]) != 64:
            raise ValueError(f"invalid SHA-256 for {key}")
        expected[key] = row

    actual_rows, scan_errors = _walk_files(root)
    actual = {row["path"]: row for row in actual_rows}
    missing = sorted(set(expected) - set(actual))
    unexpected = sorted(set(actual) - set(expected))
    changed = []
    for path in sorted(set(expected) & set(actual)):
        if expected[path]["size_bytes"] != actual[path]["size_bytes"] or expected[path]["sha256"] != actual[path]["sha256"]:
            changed.append({
                "path": path,
                "expected_size": expected[path]["size_bytes"],
                "actual_size": actual[path]["size_bytes"],
                "hash_matches": expected[path]["sha256"] == actual[path]["sha256"],
            })
    return {
        "schema_version": 1,
        "valid": not (missing or unexpected or changed or scan_errors),
        "expected_file_count": len(expected),
        "actual_file_count": len(actual),
        "missing": missing,
        "unexpected": unexpected,
        "changed": changed,
        "scan_errors": scan_errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    make = sub.add_parser("create", help="create a SHA-256 manifest")
    make.add_argument("folder", type=Path)
    make.add_argument("--output", type=Path, required=True)
    verify = sub.add_parser("verify", help="verify folder against an existing manifest")
    verify.add_argument("folder", type=Path)
    verify.add_argument("manifest", type=Path)
    args = parser.parse_args()

    try:
        if args.command == "create":
            destination = args.output.expanduser().resolve(strict=False)
            report = build_manifest(args.folder, exclude=destination)
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
            print(f"Manifest created: {destination} ({report['file_count']} files, {report['total_bytes']} bytes)")
            return 0 if not report["errors"] else 2

        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        result = verify_manifest(args.folder, manifest)
        print(json.dumps(result, indent=2))
        return 0 if result["valid"] else 2
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        parser.exit(2, f"error: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
