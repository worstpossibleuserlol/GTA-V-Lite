from __future__ import annotations
import unittest
from tools.config.render_budget import (
    compare_profiles, estimate_framebuffer_bytes, estimate_texture_bytes,
    evaluate_feature_gates, render_dimensions,
)

class RenderBudgetTests(unittest.TestCase):
    def test_render_scale_pixel_budget(self):
        result = render_dimensions(1920, 1080, 0.5)
        self.assertEqual(result["render_dimensions"], [960, 540])
        self.assertEqual(result["render_pixel_percent"], 25.0)

    def test_framebuffer_memory(self):
        result = estimate_framebuffer_bytes(100, 100, 1.0, attachment_count=2, buffer_count=3)
        self.assertEqual(result["estimated_bytes"], 240000)

    def test_texture_mip_estimation(self):
        result = estimate_texture_bytes([{"width": 4, "height": 4, "format": "etc2_rgb8", "mip_levels": 3}])
        self.assertEqual(result["estimated_bytes"], 42)

    def test_profile_diff(self):
        result = compare_profiles({"graphics": {"shadows": "off"}}, {"graphics": {"shadows": "low"}})
        self.assertEqual(result["changes"][0]["path"], "graphics.shadows")

    def test_feature_gates_fail_closed(self):
        result = evaluate_feature_gates(["timeline", "descriptor"], {"timeline": True})
        self.assertEqual(result["status"], "incomplete")
        blocked = evaluate_feature_gates(["timeline"], {"timeline": False})
        self.assertEqual(blocked["status"], "blocked_by_unsupported_features")

if __name__ == "__main__":
    unittest.main()
