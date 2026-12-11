# Developer Quick Start

## Repository checks
Use Python 3.12 or newer:
- `python -m compileall -q scripts tools tests`
- `python scripts/check_repository.py`
- `python -m unittest discover -s tests/unit -v`

## Local tools
- Folder/package size audit: `python -m tools.file_audit.audit_directory /path/to/folder --output audit.json`
- Device properties: `python tools/compatibility/collect_adb_report.py --output device-report.json`
- Frame-time CSV analysis: `python tools/performance/analyze_frame_times.py capture.csv --output performance.json`

## Browser UI preview
From `ui/prototype`, run `python -m http.server 8000` and open `http://localhost:8000`.

## Important limitations
No Android Gradle project, game runtime, game-data package, or APK is included. The native Vulkan probe source is not built. Keep all proprietary game data and local diagnostic reports out of Git.
