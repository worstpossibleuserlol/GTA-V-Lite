from __future__ import annotations

import unittest
from unittest.mock import patch

from tools.compatibility.collect_adb_report import collect_report


class AdbReportTests(unittest.TestCase):
    @patch("tools.compatibility.collect_adb_report.shutil.which", return_value="/usr/bin/adb")
    @patch("tools.compatibility.collect_adb_report.run_adb")
    def test_collects_basic_properties_without_persisting_serial(self, mock_run, _which):
        def fake_run(adb, serial, args, timeout=15):
            if args == ["devices"]:
                return "List of devices attached\nSERIAL-SECRET device\n"
            key = args[-1]
            values = {
                "ro.product.manufacturer": "Infinix",
                "ro.product.model": "Infinix Note Edge",
                "ro.product.device": "X6887",
                "ro.build.version.release": "16",
                "ro.build.version.sdk": "36",
                "ro.build.id": "TEST",
                "ro.hardware": "mtk",
                "ro.soc.model": "Dimensity 7100",
                "ro.product.cpu.abi": "arm64-v8a",
                "ro.product.cpu.abilist": "arm64-v8a,armeabi-v7a",
                "ro.opengles.version": "196610",
            }
            return values.get(key, "")
        mock_run.side_effect = fake_run
        report = collect_report()
        self.assertTrue(report["arm64_v8a_available"])
        self.assertEqual(report["device"]["android_sdk"], 36)
        self.assertFalse(report["privacy"]["adb_serial_saved"])
        self.assertNotIn("SERIAL-SECRET", str(report))
        self.assertEqual(report["vulkan"]["status"], "not_queried")

    @patch("tools.compatibility.collect_adb_report.shutil.which", return_value="/usr/bin/adb")
    @patch("tools.compatibility.collect_adb_report.run_adb", return_value="List of devices attached\nA device\nB device\n")
    def test_requires_selection_when_multiple_devices_are_online(self, _run, _which):
        with self.assertRaisesRegex(RuntimeError, "found 2"):
            collect_report()


if __name__ == "__main__":
    unittest.main()
