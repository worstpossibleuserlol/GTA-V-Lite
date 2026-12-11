from __future__ import annotations
import unittest
from tools.performance.benchmark_quality import (
    analyze_telemetry, compare_runs, frame_budget, regression_gate, validate_metadata,
)

class BenchmarkQualityTests(unittest.TestCase):
    def metadata(self, run=1, **extra):
        value = {
            "device_model": "Phone", "android_build": "build", "gpu_driver": "driver",
            "runtime_revision": "abc", "scene_id": "scene-a", "graphics_profile": "low",
            "game_data_version": "v1", "resolution": "1280x720",
            "duration_seconds": 120, "run_index": run,
        }
        return {**value, **extra}

    def run_report(self, run, p95=18, p99=24, memory=300):
        return {"metadata": self.metadata(run), "frame_time_ms": {"p95": p95, "p99": p99},
                "memory_mb": {"max": memory}}

    def test_metadata_validation(self):
        self.assertEqual(validate_metadata(self.metadata()), [])
        self.assertTrue(validate_metadata({"device_model": " " }))

    def test_different_context_is_incomparable(self):
        before, after = self.run_report(1), self.run_report(2)
        after["metadata"]["gpu_driver"] = "other"
        self.assertEqual(compare_runs(before, after)["status"], "incomparable")

    def test_comparison_and_regression_gate(self):
        comparison = compare_runs(self.run_report(1), self.run_report(2, p95=21, p99=25, memory=330))
        self.assertEqual(comparison["status"], "comparable")
        self.assertEqual(regression_gate(comparison)["status"], "review_required")

    def test_frame_budget_math(self):
        result = frame_budget([10, 20, 40], 60)
        self.assertAlmostEqual(result["frame_budget_ms"], 16.6667, places=3)
        self.assertAlmostEqual(result["within_budget_percent"], 33.33, places=2)

    def test_telemetry_thresholds(self):
        result = analyze_telemetry([
            {"temperature_c": 44, "memory_mb": 100, "frame_time_ms": 40},
        ])
        self.assertEqual(result["status"], "review_required")
        self.assertEqual(len(result["warnings"]), 2)

if __name__ == "__main__":
    unittest.main()
