# GTA V Lite — Android Port Research & Development

> Compatibility first. This is the engineering foundation for investigating an Android ARM64 port. It is not a completed port, APK, emulator, or playable build.

## Target compatibility

| Item | Target | Verification |
|---|---|---|
| SoC | MediaTek Dimensity 7100 | Not tested |
| GPU | Mali-G610 MC2 | Unverified |
| Android | Android 16 | Target reported; app compatibility not tested |
| CPU ABI | ARM64 / arm64-v8a | Target requirement; runtime not tested |
| RAM | 8 GB | Reported; runtime budget unknown |
| Graphics API | Vulkan | Probe source added; not built or run |
| Game-data target | 24 GB decimal | Target only; not packaged or measured |
| Performance goal | 60 FPS experimental | Not measured; not promised |
| Gameplay scope | Story Mode first | Not implemented |

A target is not a support claim. Read the [compatibility overview](docs/compatibility/README.md) and [Mali-G610 test plan](docs/compatibility/mali-g610-test-plan.md).

## Useful developer tools

### Local package audit
`python -m tools.file_audit.audit_directory /path/to/folder --output audit.json`

Reports exact bytes, decimal GB, extension totals, largest files, and remaining space against 24,000,000,000 bytes. Add `--hashes` for exact duplicate candidates. Read-only scan. Reports may contain private file paths; do not commit them.

### Package integrity manifest
`python -m tools.package.manifest create /path/to/folder --output local-manifest.json`

`python -m tools.package.manifest verify /path/to/folder local-manifest.json`

Creates and verifies local SHA-256 file manifests. Use only for local integrity checking; manifests expose relative filenames and hashes, so do not publish proprietary inventories.

### Android device report
`python tools/compatibility/collect_adb_report.py --output device-report.json`

Collects basic Android properties and ABI through read-only ADB queries. Does not save the ADB serial or query Android ID/IMEI. Vulkan/game status remain untested.

### Vulkan inventory probe
Source: `native/vulkan-probe/`. Designed to enumerate physical-device properties, driver/API values, core features, memory heaps, queue families, selected format capabilities, limits, and extensions. JNI/CMake source is included but **has not been built or run**. It does not test presentation, shaders, renderer startup, or gameplay.

### Vulkan requirement evaluator
`python tools/compatibility/evaluate_vulkan_requirements.py vulkan-report.json renderer-requirements.json --output preflight.json`

Compares a native Vulkan inventory with a requirement file from the exact renderer/runtime. The checked-in example is intentionally incomplete and the tool refuses it. A pass means inventory requirements only; it does not prove renderer startup or game compatibility.

### Frame-time analysis
`python tools/performance/analyze_frame_times.py capture.csv --output report.json`

Calculates mean/median/P90/P95/P99/max frame times, slow-frame counts, and optional memory/temperature summaries.

### Frame-time comparison
`python tools.performance.compare_reports before.json after.json`

Compares analyzer reports. Only meaningful when test scenes, device, driver, runtime, and settings match.

### Graphics-profile validation
`python tools.config.validate_graphics_profile config/profiles/low.json`

Checks the proposed JSON profile structure. A valid config does not mean the renderer or device supports every option.

### Diagnostic redaction
`python tools.diagnostics.redact_json_report raw-report.json --output redacted-report.json`

Redacts sensitive JSON fields by key. It is not a guarantee that arbitrary free-text paths or personal data are removed; review manually before sharing.

## Project direction

- Android-first, ARM64-first.
- Compatibility qualification before runtime feature work.
- Native Android launcher and diagnostics UI.
- Vulkan capability detection before renderer tuning.
- Story Mode is the first gameplay target.
- 24 GB is the strict game-data package target, not a measured result.
- Low graphics and dynamic resolution are optimization goals.
- 60 FPS is experimental and must be measured on the actual device.
- No GTA V game files, executables, archives, copyrighted audio, or proprietary assets are stored here.

## Current engineering status

| Area | Status |
|---|---|
| Compatibility and architecture documentation | Added |
| ADB property collector | Code added; unit tests |
| Read-only package auditor | Code added; unit tests |
| SHA-256 manifest utility | Code added; unit tests |
| Frame-time analyzer/comparison | Code added; unit tests |
| Graphics profile validator | Code added; unit tests |
| JSON diagnostic redactor | Code added; unit tests |
| Native Vulkan inventory probe | Source added; not built |
| Launcher UI | Browser prototype only |
| Native Android Gradle app | Not scaffolded |
| Runtime foundation | Research only |
| Game-data importer | Specification only |
| 24 GB package | Target only; no package exists |
| Story Mode / GTA Online | Not implemented |
| APK / gameplay / FPS tests | None |

## UI prototype

A responsive browser-only launcher concept is in `ui/prototype/`. It does not access Android hardware, import game files, launch a game, or display real FPS/temperature data.

Run from `ui/prototype`:
`python -m http.server 8000`

Open `http://localhost:8000`.

## Repository layout

- `.github/` — issue templates, Dependabot, CI.
- `android/` — planned Android launcher and JNI bridge.
- `assets/` — project-owned UI assets only.
- `config/` — device target and proposed graphics profiles.
- `docs/` — compatibility, architecture, storage, performance, testing, security, release.
- `native/vulkan-probe/` — Android NDK Vulkan inventory source.
- `scripts/` — repository validation.
- `tools/` — package audit, manifest, ADB report, graphics config, performance, diagnostics.
- `tests/` — automated Python unit tests.
- `workstreams/` — focused development branches.

## Workstream branches

Eighteen focused branches cover compatibility, requirements, Android runtime, Mali/Vulkan, renderer evaluation, storage import, 24 GB packaging, launcher UI, touch controls, controller input, graphics profiles, audio, performance, diagnostics, CI, security/licensing, multiplayer research, and documentation.

## Legal and repository safety

This repository is public. Do not commit GTA V data, RPF archives, executables, extracted libraries, game audio/textures, credentials, signing keys, or private diagnostic reports. A private repository would not itself grant copyright permissions. See [content handling](docs/legal/content-handling.md).

## Contribution rule

Measure first; claim second. Every compatibility claim needs a device model, Android build, ABI, GPU driver, Vulkan feature report, runtime revision, game-data version, test steps, and result. Untested functionality must remain labelled Experimental, Proposed, or Not tested.
