from __future__ import annotations

import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from tools.android.check_16kb_alignment import (
    inspect_elf,
    parse_load_alignments,
    verify_zip_alignment,
)


class AlignmentParserTests(unittest.TestCase):
    def test_reads_multiple_program_header_alignments(self) -> None:
        output = """Program Headers:
  Type           Offset   VirtAddr           PhysAddr           FileSiz  MemSiz   Flg Align
  LOAD           0x000000 0x0000000000000000 0x0000000000000000 0x001000 0x001000 R E 0x4000
  LOAD           0x001000 0x0000000000004000 0x0000000000004000 0x001000 0x002000 RW  0x1000
"""
        self.assertEqual(parse_load_alignments(output), [0x4000, 0x1000])

    def test_no_load_headers_is_not_a_pass(self) -> None:
        self.assertEqual(parse_load_alignments("There are no program headers."), [])

    @patch("tools.android.check_16kb_alignment.subprocess.run")
    def test_zipalign_result_is_preserved(self, run) -> None:
        run.return_value.returncode = 0
        run.return_value.stdout = "Verification successful"
        run.return_value.stderr = ""
        result = verify_zip_alignment(Path("app.apk"), Path("zipalign"))
        self.assertEqual(result["status"], "aligned")
        self.assertEqual(run.call_args.args[0][1:4], ["-c", "-P", "16"])

    @patch("tools.android.check_16kb_alignment.subprocess.run")
    def test_zipalign_failure_is_not_suppressed(self, run) -> None:
        run.return_value.returncode = 1
        run.return_value.stdout = ""
        run.return_value.stderr = "not aligned"
        result = verify_zip_alignment(Path("app.apk"), Path("zipalign"))
        self.assertEqual(result["status"], "unaligned_or_failed")
        self.assertEqual(result["exit_code"], 1)

    @patch("tools.android.check_16kb_alignment.subprocess.run")
    def test_inspects_every_native_library(self, run) -> None:
        run.return_value.returncode = 0
        run.return_value.stdout = (
            "  LOAD 0x000000 0x0 0x0 0x1000 0x1000 R E 0x4000\n"
            "  LOAD 0x001000 0x4000 0x4000 0x1000 0x1000 RW 0x4000\n"
        )
        run.return_value.stderr = ""
        with tempfile.TemporaryDirectory() as directory:
            apk = Path(directory) / "sample.apk"
            with zipfile.ZipFile(apk, "w") as archive:
                archive.writestr("lib/arm64-v8a/libsample.so", b"fake-elf")
                archive.writestr("assets/readme.txt", b"not native")
            report = inspect_elf(apk, Path("llvm-readelf"))
        self.assertEqual(report["native_library_count"], 1)
        self.assertTrue(report["all_elf_load_segments_16kb_aligned"])
        self.assertEqual(run.call_count, 1)


if __name__ == "__main__":
    unittest.main()
