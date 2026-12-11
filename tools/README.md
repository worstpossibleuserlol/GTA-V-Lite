# Developer Tools

| Tool | Purpose | Status |
|---|---|---|
| `tools/file_audit/audit_directory.py` | Read-only folder byte/count/extension analysis and optional duplicate hashes | Added |
| `tools/package/manifest.py` | Local SHA-256 manifest create/verify | Added |
| `tools/package/package_safety.py` | Manifest diff, storage estimate, path validation, collision detection, ZIP catalog audit | Added |
| `tools/compatibility/collect_adb_report.py` | Read-only Android property and ABI report | Added |
| `tools/compatibility/qualification.py` | Device profile, report diff, inventory, claim evidence, device matrix | Added |
| `tools/config/validate_graphics_profile.py` | Validate proposed graphics profile JSON | Added |
| `tools/config/render_budget.py` | Render scale, framebuffer, texture budget, profile diff, feature gates | Added |
| `tools/performance/analyze_frame_times.py` | Frame-time percentiles and slow-frame analysis | Added |
| `tools/performance/benchmark_quality.py` | Metadata checks, comparable runs, regression gate, frame budget, telemetry | Added |
| `tools/android/apk_audit.py` | APK structure, native ABI/ELF, archive safety, artifact SHA-256 | Added |
| `tools/diagnostics/redact_json_report.py` | Redact common sensitive JSON fields | Added |
| `tools/quality/repository_guard.py` | Markdown links, public-content scan, secret scan, release gate, dependency inventory | Added |
| `native/vulkan-probe/` | Android Vulkan physical-device inventory | Source only; not built |

All tools are local. Package manifests and audit reports can expose file names and hashes. Diagnostic redaction is key-based and requires manual review. Secret scanning is heuristic. APK and memory estimates do not replace Android SDK tools or device testing. No tool downloads, extracts, or executes proprietary game data.
