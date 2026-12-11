from __future__ import annotations
import unittest
from tools.compatibility.qualification import (
    assess_device_inventory, build_device_matrix, compare_device_reports,
    validate_compatibility_claim, validate_device_profile,
)

class QualificationTests(unittest.TestCase):
    def setUp(self):
        self.profile = {
            "profile_id": "example", "manufacturer": "Example", "model": "Phone",
            "soc": "Example SoC", "gpu": "Example GPU", "android_api": 36,
            "primary_abi": "arm64-v8a", "ram_gb": 8,
        }

    def test_profile_requires_real_values(self):
        self.assertEqual(validate_device_profile(self.profile), [])
        broken = {**self.profile, "android_api": True, "primary_abi": "arm"}
        self.assertEqual(len(validate_device_profile(broken)), 2)

    def test_report_diff_ignores_capture_time(self):
        before = {"captured_at": "a", "device": {"model": "A", "sdk": 35}}
        after = {"captured_at": "b", "device": {"model": "A", "sdk": 36}}
        result = compare_device_reports(before, after)
        self.assertEqual([x["field"] for x in result["changed"]], ["device.sdk"])

    def test_inventory_is_fail_closed(self):
        incomplete = assess_device_inventory({}, {})
        self.assertEqual(incomplete["status"], "incomplete_or_blocked")
        ready = assess_device_inventory(
            {"arm64_v8a_available": True, "device": {"android_sdk": 36}},
            {"status": "inventory_requirements_met"},
        )
        self.assertEqual(ready["status"], "inventory_requirements_met")
        self.assertEqual(ready["gameplay"], "not_verified")

    def test_passing_claim_requires_on_device_measurement(self):
        claim = {
            "device": "Phone", "android_build": "build", "abi": "arm64-v8a",
            "gpu_driver": "driver", "runtime_revision": "abc", "game_data_version": "v1",
            "test_steps": ["launch", "play scene"], "result": "pass",
        }
        self.assertTrue(validate_compatibility_claim(claim))
        claim["measured_on_device"] = True
        self.assertEqual(validate_compatibility_claim(claim), [])

    def test_matrix_marks_invalid_profile(self):
        result = build_device_matrix([self.profile, {"model": "missing"}])
        self.assertEqual(result["devices"][0]["status"], "unverified")
        self.assertEqual(result["devices"][1]["status"], "invalid_profile")

if __name__ == "__main__":
    unittest.main()
