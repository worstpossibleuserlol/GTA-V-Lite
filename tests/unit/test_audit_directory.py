from __future__ import annotations
import tempfile, unittest
from pathlib import Path
from tools.file_audit.audit_directory import audit_directory

class AuditDirectoryTests(unittest.TestCase):
    def test_reports_byte_total_and_target_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "one.bin").write_bytes(b"12345")
            (root / "two.txt").write_bytes(b"abc")
            result = audit_directory(root)
            self.assertEqual(result["file_count"], 2)
            self.assertEqual(result["total_bytes"], 8)
            self.assertEqual(result["target_status"], "within_target")
            self.assertIsNone(result["duplicate_candidates"])

    def test_hashes_detect_exact_duplicates(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.dat").write_bytes(b"same")
            (root / "b.dat").write_bytes(b"same")
            result = audit_directory(root, include_hashes=True)
            self.assertEqual(len(result["duplicate_candidates"]), 1)
            self.assertEqual(len(result["duplicate_candidates"][0]["paths"]), 2)

    def test_rejects_file_as_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            file_path = Path(tmp) / "file.txt"
            file_path.write_text("x", encoding="utf-8")
            with self.assertRaises(ValueError):
                audit_directory(file_path)

if __name__ == "__main__":
    unittest.main()
