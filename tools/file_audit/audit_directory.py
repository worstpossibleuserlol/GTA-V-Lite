#!/usr/bin/env python3
"""Read-only local folder audit for size, file counts, extensions, and optional hashes."""
from __future__ import annotations
import argparse, hashlib, json, os, sys
from collections import Counter
from pathlib import Path
from typing import Any

PACKAGE_TARGET_BYTES = 24_000_000_000

def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()

def audit_directory(root: Path, include_hashes: bool = False, top: int = 20) -> dict[str, Any]:
    root = root.expanduser().resolve(strict=True)
    if not root.is_dir():
        raise ValueError(f"not a directory: {root}")
    total_bytes = file_count = directory_count = 0
    extension_bytes: Counter[str] = Counter()
    extension_counts: Counter[str] = Counter()
    largest: list[tuple[int, str]] = []
    hash_paths: dict[str, list[str]] = {}
    errors: list[dict[str, str]] = []

    def record_walk_error(exc: OSError) -> None:
        raw_path = getattr(exc, "filename", None) or str(root)
        try:
            relative = Path(raw_path).relative_to(root).as_posix()
        except ValueError:
            relative = "[root]"
        errors.append({"path": relative, "error": str(exc)})

    for current, dirs, files in os.walk(root, topdown=True, followlinks=False, onerror=record_walk_error):
        current_path = Path(current)
        safe_dirs = []
        for name in dirs:
            candidate = current_path / name
            if candidate.is_symlink():
                errors.append({"path": candidate.relative_to(root).as_posix(), "error": "symlink directory skipped"})
            else:
                safe_dirs.append(name)
                directory_count += 1
        dirs[:] = safe_dirs
        for name in files:
            path = current_path / name
            relative = path.relative_to(root).as_posix()
            try:
                if path.is_symlink():
                    errors.append({"path": relative, "error": "symlink file skipped"})
                    continue
                if not path.is_file():
                    continue
                size = path.stat().st_size
                total_bytes += size
                file_count += 1
                ext = path.suffix.lower() or "[no extension]"
                extension_bytes[ext] += size
                extension_counts[ext] += 1
                largest.append((size, relative))
                if include_hashes:
                    hash_paths.setdefault(sha256_file(path), []).append(relative)
            except OSError as exc:
                errors.append({"path": relative, "error": str(exc)})
    largest.sort(key=lambda item: item[0], reverse=True)
    duplicates = [{"sha256": digest, "paths": paths} for digest, paths in hash_paths.items() if len(paths) > 1]
    ratio = total_bytes / PACKAGE_TARGET_BYTES
    return {
        "schema_version": 1, "root": str(root), "read_only": True,
        "file_count": file_count, "directory_count": directory_count,
        "total_bytes": total_bytes, "total_gb_decimal": round(total_bytes / 1e9, 6),
        "target_bytes": PACKAGE_TARGET_BYTES, "target_gb_decimal": 24,
        "target_ratio": round(ratio, 6),
        "target_status": "over_target" if total_bytes > PACKAGE_TARGET_BYTES else "within_target",
        "remaining_bytes": max(0, PACKAGE_TARGET_BYTES - total_bytes),
        "extension_summary": [
            {"extension": ext, "files": extension_counts[ext], "bytes": extension_bytes[ext]}
            for ext in sorted(extension_counts, key=extension_bytes.get, reverse=True)
        ],
        "largest_files": [{"bytes": size, "path": path} for size, path in largest[:max(1, top)]],
        "duplicate_candidates": duplicates if include_hashes else None,
        "errors": errors,
        "warning": "Size alone does not establish package completeness or game-version compatibility."
    }

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="local folder to scan (read-only)")
    parser.add_argument("--hashes", action="store_true", help="hash every file to find exact duplicates; can take time")
    parser.add_argument("--top", type=int, default=20, help="number of largest files to report")
    parser.add_argument("--output", type=Path, help="write JSON report to this path instead of stdout")
    args = parser.parse_args()
    if args.top < 1:
        parser.error("--top must be at least 1")
    try:
        report = audit_directory(args.folder, args.hashes, args.top)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    serialized = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.expanduser().write_text(serialized, encoding="utf-8")
        print(f"Report written to: {args.output}")
    else:
        print(serialized, end="")
    print(f"Scanned {report['file_count']} files: {report['total_gb_decimal']:.3f} GB decimal; target: {report['target_status']}.", file=sys.stderr)
    return 0 if not report["errors"] else 2

if __name__ == "__main__":
    raise SystemExit(main())
