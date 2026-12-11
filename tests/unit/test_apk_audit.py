from __future__ import annotations
import hashlib
import tempfile
import unittest
import zipfile
from pathlib import Path
from tools.android.apk_audit import audit_apk, inspect_elf_header, verify_artifact_manifest

def fake_arm64_elf():
    data = bytearray(64)
    data[:4] = b"\x7fELF"
    data[4] = 2
    data[5] = 1
    data[18:20] = (183).to_bytes(2, "little")
    return bytes(data)

class ApkAuditTests(unittest.TestCase):
    def test_elf_identifies_aarch64(self):
        result = inspect_elf_header(fake_arm64_elf())
        self.assertTrue(result["is_aarch64"])
        self.assertEqual(result["elf_class_bits"], 64)

    def test_invalid_elf(self):
        self.assertFalse(inspect_elf_header(b"not elf")["valid_elf"])

    def test_apk_structure_and_native_abi(self):
        with tempfile.TemporaryDirectory() as tmp:
            apk = Path(tmp) / "test.apk"
            with zipfile.ZipFile(apk, "w") as zf:
                zf.writestr("AndroidManifest.xml", b"manifest")
                zf.writestr("classes.dex", b"dex")
                zf.writestr("lib/arm64-v8a/libprobe.so", fake_arm64_elf())
            result = audit_apk(apk)
            self.assertEqual(result["status"], "archive_structure_clean")
            self.assertEqual(result["native_abis"], {"arm64-v8a": ["lib/arm64-v8a/libprobe.so"]})

    def test_apk_flags_traversal_and_wrong_abi(self):
        with tempfile.TemporaryDirectory() as tmp:
            apk = Path(tmp) / "test.apk"
            with zipfile.ZipFile(apk, "w") as zf:
                zf.writestr("AndroidManifest.xml", b"manifest")
                zf.writestr("classes.dex", b"dex")
                zf.writestr("../escape", b"x")
                zf.writestr("lib/armeabi-v7a/libbad.so", fake_arm64_elf())
            result = audit_apk(apk)
            self.assertEqual(result["status"], "review_required")
            self.assertIn("unsafe_archive_paths", result["issues"])
            self.assertIn("unexpected_native_abi", result["issues"])

    def test_artifact_checksum(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "app.apk"
            path.write_bytes(b"apk")
            manifest = {"size_bytes": 3, "sha256": hashlib.sha256(b"apk").hexdigest()}
            self.assertTrue(verify_artifact_manifest(path, manifest)["valid"])
            self.assertFalse(verify_artifact_manifest(path, {**manifest, "size_bytes": 4})["valid"])

if __name__ == "__main__":
    unittest.main()
