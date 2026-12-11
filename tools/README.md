# Developer Tools

## Local tools
- Read-only file/package audit: tools/file_audit/audit_directory.py
- Android property report via ADB: tools/compatibility/collect_adb_report.py
- Frame-time CSV analysis: tools/performance/analyze_frame_times.py
- Native Vulkan inventory probe source: native/vulkan-probe/

## Examples
`python -m tools.file_audit.audit_directory /path/to/folder --output audit.json`

`python tools/compatibility/collect_adb_report.py --output device-report.json`

`python tools/performance/analyze_frame_times.py capture.csv --output performance.json`

All tools are local-first. Review diagnostic and package reports before sharing; they may contain file paths or device details. Vulkan and gameplay status must not be inferred from the ADB report alone.
