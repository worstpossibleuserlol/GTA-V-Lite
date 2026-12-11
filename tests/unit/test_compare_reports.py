from __future__ import annotations
import unittest
from tools.performance.compare_reports import compare

class CompareReportsTests(unittest.TestCase):
    def test_calculates_frame_time_delta(self):
        before={"source":"old.csv","frame_time_ms":{"mean":20,"p90":22,"p95":24,"p99":28,"max":30}}
        after={"source":"new.csv","frame_time_ms":{"mean":16,"p90":19,"p95":20,"p99":24,"max":27}}
        report=compare(before,after)
        self.assertEqual(report["frame_time_comparison"]["mean"]["change_percent"],-20.0)
        self.assertEqual(report["frame_time_comparison"]["mean"]["interpretation"],"faster_or_equal")

if __name__ == "__main__":
    unittest.main()
