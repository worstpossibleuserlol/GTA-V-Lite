from __future__ import annotations
import tempfile
import unittest
from pathlib import Path
from tools.package.manifest import build_manifest, verify_manifest

class ManifestTests(unittest.TestCase):
    def test_manifest_and_verify(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.txt").write_text("hello", encoding="utf-8")
            manifest = build_manifest(root)
            self.assertEqual(manifest["total_bytes"], 5)
            self.assertTrue(verify_manifest(root, manifest)["valid"])

    def test_detects_changed_and_unexpected_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.txt").write_text("hello", encoding="utf-8")
            manifest = build_manifest(root)
            (root / "a.txt").write_text("changed", encoding="utf-8")
            (root / "extra.txt").write_text("extra", encoding="utf-8")
            result = verify_manifest(root, manifest)
            self.assertFalse(result["valid"])
            self.assertEqual(len(result["changed"]), 1)
            self.assertEqual(result["unexpected"], ["extra.txt"])

    def test_rejects_path_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            malicious = {"schema_version":1,"algorithm":"sha256","files":[
                {"path":"../outside","size_bytes":1,"sha256":"0"*64}]}
            with self.assertRaises(ValueError):
                verify_manifest(root, malicious)

if __name__ == "__main__":
    unittest.main()
