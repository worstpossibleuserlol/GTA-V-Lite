#!/usr/bin/env python3
"""Verify 16 KB ELF LOAD alignment and APK ZIP alignment for native Android libraries."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path
from typing import Any

PAGE_SIZE = 16_384
LOAD_PATTERN = re.compile(r"^\s*LOAD\s+.+?\s+(0x[0-9a-fA-F]+)\s*$")


def parse_load_alignments(readelf_output: str) -> list[int]:
    alignments: list[int] = []
    for line in readelf_output.splitlines():
        match = LOAD_PATTERN.match(line)
        if match:
            alignments.append(int(match.group(1), 16))
    return alignments


def inspect_elf(apk: Path, llvm_readelf: Path) -> dict[str, Any]:
    results: list[dict[str, Any]] = []
    with zipfile.ZipFile(apk) as archive:
        libraries = [
            info for info in archive.infolist()
            if not info.is_dir() and info.filename.endswith(".so") and info.filename.startswith("lib/")
        ]
        for index, info in enumerate(libraries):
            with tempfile.TemporaryDirectory(prefix="gtavl-16k-") as temp_dir:
                library_path = Path(temp_dir) / f"library_{index}.so"
                with archive.open(info, "r") as source, library_path.open("wb") as destination:
                    while chunk := source.read(1024 * 1024):
                        destination.write(chunk)
                process = subprocess.run(
                    [str(llvm_readelf), "-lW", str(library_path)],
                    capture_output=True,
                    text=True,
                    check=False,
                    timeout=30,
                )
                if process.returncode != 0:
                    results.append({
                        "library": info.filename,
                        "status": "inspection_failed",
                        "error": (process.stderr or process.stdout).strip()[:600],
                        "load_alignments": [],
                    })
                    continue
                alignments = parse_load_alignments(process.stdout)
                aligned = bool(alignments) and all(value >= PAGE_SIZE for value in alignments)
                results.append({
                    "library": info.filename,
                    "status": "aligned" if aligned else "unaligned_or_unreadable",
                    "load_alignments": [f"0x{value:x}" for value in alignments],
                })

    return {
        "native_library_count": len(results),
        "libraries": results,
        "all_elf_load_segments_16kb_aligned": bool(results) and all(
            item["status"] == "aligned" for item in results
        ),
    }


def verify_zip_alignment(apk: Path, zipalign: Path) -> dict[str, Any]:
    process = subprocess.run(
        [str(zipalign), "-c", "-P", "16", "-v", "4", str(apk)],
        capture_output=True,
        text=True,
        check=False,
        timeout=60,
    )
    return {
        "status": "aligned" if process.returncode == 0 else "unaligned_or_failed",
        "exit_code": process.returncode,
        "output_tail": (process.stdout + "\n" + process.stderr).strip()[-1200:],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("apk", type=Path)
    parser.add_argument("--llvm-readelf", type=Path, required=True)
    parser.add_argument("--zipalign", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    apk = args.apk.resolve()
    if not apk.is_file():
        parser.error(f"APK does not exist: {apk}")
    if not args.llvm_readelf.is_file():
        parser.error(f"llvm-readelf does not exist: {args.llvm_readelf}")
    if not args.zipalign.is_file():
        parser.error(f"zipalign does not exist: {args.zipalign}")

    try:
        elf_report = inspect_elf(apk, args.llvm_readelf)
        zip_report = verify_zip_alignment(apk, args.zipalign)
    except (OSError, zipfile.BadZipFile, subprocess.TimeoutExpired) as exc:
        parser.exit(2, f"inspection failed: {exc}\n")

    report = {
        "schema_version": 1,
        "apk": apk.name,
        "elf": elf_report,
        "apk_zip_alignment": zip_report,
        "passed": elf_report["all_elf_load_segments_16kb_aligned"] and zip_report["status"] == "aligned",
        "note": "This verifies file alignment only; it does not prove behavior on a 16 KB Android kernel/device."
    }
    rendered = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
