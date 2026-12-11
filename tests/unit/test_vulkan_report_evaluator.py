from __future__ import annotations
import unittest
from tools.vulkan.evaluate_report import evaluate

class VulkanReportEvaluatorTests(unittest.TestCase):
    def report(self):
        return {
            "schema_version": 1,
            "devices": [{
                "index": 0,
                "name": "Synthetic GPU",
                "device_extensions": ["VK_KHR_example"],
                "features": {"sampler_anisotropy": True},
                "format_features": [{"name":"rgba8_unorm","optimal_tiling_flags":7}]
            }]
        }

    def test_empty_requirements_stay_unknown(self):
        result=evaluate(self.report(),{"schema_version":1,"required_extensions":[],"required_features":[],"required_formats":[]})
        self.assertEqual(result["devices"][0]["status"],"unknown_no_requirements_defined")
        self.assertEqual(result["game_runtime_compatibility"],"not_determined")

    def test_all_declared_requirements_met(self):
        requirements={"schema_version":1,"required_extensions":["VK_KHR_example"],
          "required_features":["sampler_anisotropy"],
          "required_formats":[{"name":"rgba8_unorm","required_optimal_tiling_flags":3}]}
        result=evaluate(self.report(),requirements)
        self.assertEqual(result["devices"][0]["status"],"requirements_met_for_this_probe_only")

    def test_missing_feature_blocks_requirement_check(self):
        requirements={"schema_version":1,"required_extensions":["VK_NOT_PRESENT"],
          "required_features":["texture_compression_bc"],"required_formats":[]}
        result=evaluate(self.report(),requirements)
        device=result["devices"][0]
        self.assertEqual(device["status"],"requirements_not_met")
        self.assertIn("texture_compression_bc",device["missing_features"])
        self.assertIn("VK_NOT_PRESENT",device["missing_extensions"])

if __name__ == "__main__": unittest.main()
