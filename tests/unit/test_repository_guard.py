from __future__ import annotations
import hashlib
import tempfile
import unittest
from pathlib import Path
from tools.quality.repository_guard import (
    check_markdown_links, evaluate_release_checklist, inventory_declared_dependencies,
    scan_repository_policy, scan_secret_patterns,
)

class RepositoryGuardTests(unittest.TestCase):
    def test_markdown_internal_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "target.md").write_text("# target", encoding="utf-8")
            (root / "README.md").write_text("[ok](target.md) [bad](missing.md) https://example.com", encoding="utf-8")
            result = check_markdown_links(root)
            self.assertEqual(result["status"], "broken_links_found")
            self.assertEqual(result["broken_links"][0]["target"], "missing.md")

    def test_policy_scanner(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "large.txt").write_bytes(b"12345")
            (root / "game.rpf").write_bytes(b"x")
            result = scan_repository_policy(root, max_file_bytes=4)
            self.assertEqual(result["status"], "review_required")
            self.assertEqual(len(result["oversized_files"]), 1)
            self.assertEqual(len(result["prohibited_game_asset_files"]), 1)

    def test_secret_scan_redacts_match(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            token = "ghp_" + ("A" * 24)
            (root / "sample.txt").write_text("token=" + token, encoding="utf-8")
            result = scan_secret_patterns(root)
            self.assertEqual(result["status"], "review_required")
            rendered = str(result)
            self.assertNotIn(token, rendered)
            self.assertEqual(result["findings"][0]["category"], "github_token")

    def test_release_gate_fails_closed(self):
        self.assertEqual(evaluate_release_checklist({})["status"], "blocked")
        evidence = {
            "source_commit": "abc", "artifact_sha256": "a" * 64,
            "android_abi": "arm64-v8a", "release_notes": "notes",
            "signature_verified": True, "no_proprietary_assets": True,
            "third_party_notices_included": True, "compatibility_matrix_updated": True,
            "experimental_features_labeled": True, "privacy_reviewed": True,
            "package_audit_passed": True,
        }
        self.assertEqual(evaluate_release_checklist(evidence)["status"], "ready_for_human_release_review")

    def test_dependency_inventory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pyproject = root / "pyproject.toml"
            pyproject.write_text('[project]\ndependencies = ["sample-lib>=1.2"]\n', encoding="utf-8")
            gradle = root / "build.gradle.kts"
            gradle.write_text('dependencies { implementation("org.example:thing:2.0") }\n', encoding="utf-8")
            result = inventory_declared_dependencies(pyproject, [gradle])
            self.assertEqual(result["dependency_count"], 2)
            self.assertEqual(result["dependencies"][0]["ecosystem"], "maven")

if __name__ == "__main__":
    unittest.main()
