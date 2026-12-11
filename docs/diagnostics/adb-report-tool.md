# ADB Device Report Tool

The ADB collector is read-only and gathers basic Android properties, Android SDK level, and supported ABI values. It does not query Android ID, IMEI, ADB serial, or build fingerprint. Vulkan and runtime status remain explicitly Not queried / Not tested.

Requirements: Android Platform Tools installed, USB debugging enabled on a device you control, and one online ADB device (or select one with --serial).

Run:
`python tools/compatibility/collect_adb_report.py --output device-report.json`

When more than one device is connected:
`python tools/compatibility/collect_adb_report.py --serial YOUR_ADB_SERIAL --output device-report.json`

The serial is used only to select the device and is not saved in the report. Review the report before sharing it.
