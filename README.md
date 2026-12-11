# GTA V Lite — Android Port Research & Development

> Compatibility first. This repository is the engineering foundation for investigating a GTA V Android ARM64 port. It is not a completed port, APK, emulator, or playable build.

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

These are real local utilities added to the repository:

### 1. Package and folder auditor
`python -m tools.file_audit.audit_directory /path/to/local/folder --output audit.json`

Reports exact bytes, decimal GB, extensions, largest files, and remaining space against the 24,000,000,000-byte target. Add `--hashes` to find exact duplicate files. The scan is read-only; reports can reveal private paths and should not be committed.

### 2. Android ADB device report
`python tools/compatibility/collect_adb_report.py --output device-report.json`

Collects basic device properties and ABI values. Does not save the ADB serial or query Android ID/IMEI. Vulkan and game-runtime status remain explicitly untested.

### 3. Frame-time analyzer
`python tools/performance/analyze_frame_times.py capture.csv --output performance.json`

Calculates frame-time percentiles, derived FPS, slow-frame counts, and optional memory/temperature summaries. Use real captured samples; the example CSV is synthetic.

### 4. Native Vulkan inventory probe
Source: `native/vulkan-probe/`. It is designed to enumerate Vulkan physical devices, core properties, limits, features, memory heaps, queue families, and device extensions. Android JNI integration is supplied. It has **not been built or run** because the Android Gradle module is not scaffolded.

## Project direction

- Android-first, ARM64-first.
- Compatibility qualification before game/runtime feature work.
- Native Android launcher and diagnostics UI.
- Vulkan capability detection before renderer tuning.
- Story Mode is the initial gameplay scope.
- 24 GB is the strict game-data package target, not a measured result.
- Low graphics and dynamic resolution are optimization goals.
- 60 FPS is experimental and must be measured on the actual device.
- No GTA V game files, executables, archives, or proprietary assets are stored here.

## Current engineering status

| Area | Status |
|---|---|
| Compatibility and architecture documentation | Added |
| ADB property collector | Code added; tests in CI |
| Local 24 GB package auditor | Code added; tests in CI |
| Frame-time analyzer | Code added; tests in CI |
| Vulkan probe | Native source added; not built |
| Android launcher | Browser prototype only |
| Native Android Gradle app | Not scaffolded |
| Runtime foundation | Research only |
| Game-data importer | Specification only |
| 24 GB package | Target only; no package exists |
| Story Mode / GTA Online | Not implemented |
| APK / gameplay / FPS tests | None |

## UI prototype

A responsive browser-only launcher concept is in `ui/prototype/`. It demonstrates navigation and proposed screens only. It does not access Android hardware, import game files, launch a game, or display real FPS/temperature data.

Run it from a computer with Python 3:
1. Open a terminal in `ui/prototype`.
2. Run `python -m http.server 8000`.
3. Open `http://localhost:8000`.

## Architecture and documentation

- `docs/compatibility/` — target device, Vulkan, runtime requirements, verification matrix.
- `docs/architecture/` — runtime boundary, Android lifecycle, threading, error catalog.
- `docs/storage/` — import flow, 24 GB package target, package and install-space audits.
- `docs/performance/` — benchmark protocol and CSV format.
- `docs/testing/` — test matrix, crash triage, acceptance evidence.
- `docs/security/` — dependency and diagnostic-sharing rules.
- `native/vulkan-probe/` — native Vulkan inventory source.
- `tools/` — local folder, ADB, and performance utilities.
- `tests/` — automated Python unit tests.
- `workstreams/` — branch-specific scope and acceptance criteria.

## Workstream branches

Eighteen focused branches cover compatibility, requirements, Android runtime, Mali/Vulkan, renderer evaluation, storage import, 24 GB packaging, launcher UI, touch controls, controller input, graphics profiles, audio, performance, diagnostics, CI, security/licensing, multiplayer research, and documentation.

## Legal and repository safety

This repository is currently public. Do not commit GTA V data, RPF archives, executables, extracted libraries, game audio/textures, credentials, signing keys, or private diagnostic dumps. A private repository would not itself grant copyright permissions. See [content handling](docs/legal/content-handling.md).

## Contribution rule

Measure first; claim second. Every compatibility claim needs a device model, Android build, ABI, GPU driver, Vulkan feature report, runtime revision, game-data version, test steps, and result. Untested functionality must remain labelled Experimental, Proposed, or Not tested.
