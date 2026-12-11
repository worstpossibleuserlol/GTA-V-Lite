from __future__ import annotations
import tempfile, unittest
from pathlib import Path
from tools.performance.analyze_frame_times import analyze_csv, percentile

class FrameTimeTests(unittest.TestCase):
    def test_percentile_interpolation(self):
        self.assertAlmostEqual(percentile([10.0, 20.0, 30.0, 40.0], 50), 25.0)

    def test_analyzes_frame_time_memory_temperature(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "capture.csv"
            source.write_text("frame_time_ms,memory_mb,temperature_c\n16.0,100,35.0\n20.0,120,37.0\n", encoding="utf-8")
            report = analyze_csv(source)
            self.assertEqual(report["sample_count"], 2)
            self.assertEqual(report["slow_frames"]["over_16_67ms"], 1)
            self.assertEqual(report["memory_mb"]["max"], 120.0)
            self.assertEqual(report["temperature_c"]["max"], 37.0)

    def test_requires_frame_time_column(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "bad.csv"
            source.write_text("fps\n60\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                analyze_csv(source)

if __name__ == "__main__":
    unittest.main()
