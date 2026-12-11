from __future__ import annotations
import unittest
from tools.config.validate_graphics_profile import validate_profile

class GraphicsProfileTests(unittest.TestCase):
    def valid(self):
        return {
            "profile_id":"test","status":"proposed",
            "display":{"dynamic_resolution":True,"render_scale_min":0.5,"render_scale_max":1.0},
            "graphics":{k:"low" for k in ("texture_quality","shadow_quality","reflection_quality","effects_quality","population_density","distance_scaling")},
            "frame_pacing":{"target_fps":30}
        }

    def test_valid_profile(self):
        self.assertEqual(validate_profile(self.valid()), [])

    def test_invalid_scale_order_and_fps(self):
        profile=self.valid()
        profile["display"]["render_scale_min"]=0.9
        profile["display"]["render_scale_max"]=0.5
        profile["frame_pacing"]["target_fps"]=75
        errors=validate_profile(profile)
        self.assertTrue(any("must not exceed" in e for e in errors))
        self.assertTrue(any("target_fps" in e for e in errors))

if __name__ == "__main__":
    unittest.main()
