# Developer Tools

| Tool | Purpose | Status |
|---|---|---|
| `tools/file_audit/audit_directory.py` | Read-only folder byte/count/extension analysis and optional duplicate hashes | Added |
| `tools/package/manifest.py` | Local SHA-256 manifest create/verify | Added |
| `tools/compatibility/collect_adb_report.py` | Read-only Android property and ABI report | Added |
| `tools/config/validate_graphics_profile.py` | Validate proposed profile JSON | Added |
| `tools/performance/analyze_frame_times.py` | Frame-time percentiles and slow-frame analysis | Added |
| `tools/performance/compare_reports.py` | Compare two frame-time analysis reports | Added |
| `tools/diagnostics/redact_json_report.py` | Redact common sensitive JSON fields | Added |
| `native/vulkan-probe/` | Android Vulkan physical-device inventory | Source only; not built |

All tools run locally. Package manifests and audit reports can expose file names and hashes. Review and keep them private when they relate to proprietary content. Diagnostic redaction is key-based and requires manual review. No tool downloads game data or communicates with external servers.
