from __future__ import annotations
import unittest
from tools.compatibility.evaluate_vulkan_requirements import evaluate

class VulkanRequirementsTests(unittest.TestCase):
    def report(self):
        return {
            "status":"enumerated",
            "devices":[{
                "name":"Sample GPU","vendor_id":1,"device_id":2,
                "api_version":{"major":1,"minor":2,"patch":0},
                "extensions_status":"enumerated",
                "device_extensions":["VK_KHR_swapchain","VK_EXT_sample"],
                "features":{"sampler_anisotropy":True,"geometry_shader":False},
                "limits":{"maxImageDimension2D":8192},
                "format_features":[{"name":"rgba8_unorm","optimal_tiling_flags":7}]
            }]
        }

    def requirements(self):
        return {
            "status":"approved","profile_id":"unit-test",
            "minimum_api_version":{"major":1,"minor":1,"patch":0},
            "required_extensions":["VK_KHR_swapchain"],
            "required_features":["sampler_anisotropy"],
            "minimum_limits":{"maxImageDimension2D":4096},
            "required_formats":[{"name":"rgba8_unorm","minimum_optimal_tiling_flags":3}]
        }

    def test_inventory_requirements_met(self):
        result=evaluate(self.report(),self.requirements())
        self.assertEqual(result["status"],"inventory_requirements_met")

    def test_detects_missing_extension_feature_and_format_bits(self):
        requirements=self.requirements()
        requirements["required_extensions"].append("VK_MISSING_extension")
        requirements["required_features"].append("geometry_shader")
        requirements["required_formats"][0]["minimum_optimal_tiling_flags"]=15
        result=evaluate(self.report(),requirements)
        self.assertEqual(result["status"],"blocked_by_inventory")
        self.assertIn("extension:VK_MISSING_extension",result["failures"])
        self.assertIn("feature:geometry_shader",result["failures"])
        self.assertIn("format_flags:rgba8_unorm",result["failures"])

    def test_refuses_unapproved_example_requirements(self):
        requirements=self.requirements()
        requirements["status"]="incomplete"
        with self.assertRaises(ValueError):
            evaluate(self.report(),requirements)

    def test_reports_unknown_when_extensions_are_not_measured(self):
        report=self.report()
        report["devices"][0]["extensions_status"]="failed"
        result=evaluate(report,self.requirements())
        self.assertEqual(result["status"],"incomplete")
        self.assertIn("device_extensions",result["unknown"])

if __name__ == "__main__":
    unittest.main()
