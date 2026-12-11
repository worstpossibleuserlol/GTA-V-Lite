from __future__ import annotations
import tempfile
import unittest
import zipfile
from pathlib import Path
from tools.package.package_safety import (
    compare_manifests, estimate_staging_space, find_normalized_collisions,
    inspect_zip_catalog, validate_relative_paths,
)

class PackageSafetyTests(unittest.TestCase):
    def manifest(self, rows):
        return {"schema_version": 1, "algorithm": "sha256", "files": rows}

    def row(self, path, digest="a" * 64, size=4):
        return {"path": path, "sha256": digest, "size_bytes": size}

    def test_manifest_diff(self):
        result = compare_manifests(
            self.manifest([self.row("keep"), self.row("old")]),
            self.manifest([self.row("keep"), self.row("new"), self.row("old", "b" * 64)]),
        )
        self.assertEqual(result["added"], ["new"])
        self.assertEqual(result["removed"], [])
        self.assertEqual(result["changed"], ["old"])

    def test_path_traversal_and_drive_paths_are_rejected(self):
        problems = validate_relative_paths(["../escape", "/absolute", "C:/drive", "ok/file", "bad\\path"])
        self.assertEqual(len(problems), 4)

    def test_unicode_casefold_collision(self):
        self.assertEqual(len(find_normalized_collisions(["Data/FILE.bin", "data/file.BIN"])), 1)

    def test_staging_estimate(self):
        result = estimate_staging_space(100, 250, staging_multiplier=1.5, reserve_bytes=50)
        self.assertTrue(result["enough_space"])
        self.assertEqual(result["required_free_bytes"], 200)

    def test_zip_catalog_never_extracts_and_flags_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / "sample.zip"
            with zipfile.ZipFile(archive, "w") as zf:
                zf.writestr("safe/data.bin", b"123")
                zf.writestr("../escape.bin", b"x")
            result = inspect_zip_catalog(archive)
            self.assertEqual(result["status"], "review_required")
            self.assertEqual(result["unsafe_paths"][0]["path"], "../escape.bin")

    def test_rejects_bad_manifests(self):
        with self.assertRaises(ValueError):
            compare_manifests(self.manifest([self.row("../bad")]), self.manifest([]))

if __name__ == "__main__":
    unittest.main()
