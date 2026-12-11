from __future__ import annotations
import unittest
from tools.android.check_16kb_alignment import PAGE_SIZE, parse_load_alignments

class ElfAlignmentTests(unittest.TestCase):
    def test_parses_multiple_load_segments(self):
        output = (
            "Program Headers:\n"
            "  Type Offset VirtAddr PhysAddr FileSiz MemSiz Flg Align\n"
            "  LOAD 0x000000 0x0000000000000000 0x0000000000000000 0x001000 0x001000 R E 0x4000\n"
            "  LOAD 0x002000 0x0000000000004000 0x0000000000004000 0x001000 0x002000 RW 0x4000\n"
        )
        self.assertEqual(parse_load_alignments(output), [PAGE_SIZE, PAGE_SIZE])

    def test_parses_legacy_four_kib_alignment(self):
        output = "  LOAD 0x000000 0x0000000000000000 0x0000000000000000 0x001000 0x001000 R E 0x1000\n"
        self.assertEqual(parse_load_alignments(output), [4096])
        self.assertLess(parse_load_alignments(output)[0], PAGE_SIZE)

    def test_ignores_non_load_program_headers(self):
        output = (
            "  PHDR 0x000040 0x0000000000000040 0x0000000000000040 0x0001c0 0x0001c0 R 0x8\n"
            "  GNU_RELRO 0x000000 0x0000000000000000 0x0000000000000000 0x000100 0x000100 R 0x1\n"
        )
        self.assertEqual(parse_load_alignments(output), [])

if __name__ == "__main__":
    unittest.main()
