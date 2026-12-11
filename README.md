# GTA V Lite — Android Port Research & Development

> Compatibility first. This is an engineering research repository for investigating an Android ARM64 port. It is not a completed port, emulator, playable build, or released APK.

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

## 30 new engineering features

The integrated feature pack adds 30 useful local capabilities across compatibility, package safety, benchmark quality, graphics budgeting, APK auditing, and repository guardrails.

**Start here:** [30-feature index](docs/feature-pack/30-features.md).

### Main tools

- **Device qualification:** validate device profiles, compare ADB reports, create fail-closed inventory assessments, lint compatibility evidence, and generate device matrices.
- **Package safety:** diff SHA-256 manifests, estimate staging space, detect filename collisions, validate paths, and inspect ZIP catalogs without extracting.
- **Benchmark quality:** validate metadata, reject incomparable runs, gate P95/P99 and memory regressions, calculate frame budgets, and summarize telemetry.
- **Graphics budgets:** estimate resolution/pixel counts, framebuffer memory, texture/mipmap memory, compare profiles, and evaluate required Vulkan features.
- **Android artifacts:** audit APK structure, inventory native ABIs, inspect ARM64 ELF identity, flag unsafe/duplicate entries, and verify artifact hashes.
- **Repository quality:** check Markdown links, flag oversized/proprietary files, scan for likely secrets with redacted output, validate release evidence, and inventory declared dependencies.

See [Developer Tools](tools/README.md) for commands and limitations. All new tools are local, read-only analyzers; they do not download, extract, execute, or modify game data.

## Existing developer tools

### Local package audit
`python -m tools.file_audit.audit_directory /path/to/folder --output audit.json`

Reports exact bytes, decimal GB, extension totals, largest files, and remaining space against 24,000,000,000 bytes. Add `--hashes` for exact duplicate candidates. Read-only scan. Reports may contain private file paths; do not commit them.

### Package integrity manifest
`python -m tools.package.manifest create /path/to/folder --output local-manifest.json`

`python -m tools.package.manifest verify /path/to/folder local-manifest.json`

Creates and verifies local SHA-256 file manifests. Keep manifests private when they relate to proprietary content.

### Android device report
`python tools/compatibility/collect_adb_report.py --output device-report.json`

Collects basic Android properties and ABI through read-only ADB queries. Does not save the ADB serial or query Android ID/IMEI. Vulkan/game status remain untested.

### Vulkan inventory probe
Source: `native/vulkan-probe/`. Designed to enumerate physical-device properties, driver/API values, core features, memory heaps, queue families, selected format capabilities, limits, and extensions. JNI/CMake source is included but **has not been built or run**. It does not test presentation, shaders, renderer startup, or gameplay.

### Existing performance and graphics tools
`python tools/performance/analyze_frame_times.py capture.csv --output report.json`

`python tools.config.validate_graphics_profile config/profiles/low.json`

Calculates frame-time statistics and validates proposed graphics-profile structure. A passing config does not prove renderer/device support.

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
| Compatibility, architecture, and workstream documentation | Added |
| Existing ADB, package, manifest, graphics, performance, and diagnostic tools | Code added; unit tests |
| 30-feature engineering tool pack | Source and unit tests added; CI validation required on each commit |
| Native Vulkan inventory probe | Source added; not built or run |
| Launcher UI | Browser prototype only |
| Native Android Gradle app | Not scaffolded on main |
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
- `android/` — Android platform compatibility source and planned launcher integration.
- `assets/` — project-owned UI assets only.
- `config/` — device targets and proposed graphics profiles.
- `docs/` — compatibility, architecture, storage, performance, testing, security, release.
- `native/vulkan-probe/` — Android NDK Vulkan inventory source.
- `scripts/` — repository validation.
- `tools/` — local package, compatibility, graphics, performance, APK, diagnostics, and quality tools.
- `tests/` — automated Python unit tests and device-test plans.

## Workstream branches

The 18 original focused workstreams remain. Six additional feature branches were added:

- [qualification/4521](https://github.com/worstpossibleuserlol/GTA-V-Lite/tree/qualification/4521)
- [storage-safety/7734](https://github.com/worstpossibleuserlol/GTA-V-Lite/tree/storage-safety/7734)
- [benchmark-quality/2186](https://github.com/worstpossibleuserlol/GTA-V-Lite/tree/benchmark-quality/2186)
- [render-budget/5309](https://github.com/worstpossibleuserlol/GTA-V-Lite/tree/render-budget/5309)
- [android-apk-quality/6412](https://github.com/worstpossibleuserlol/GTA-V-Lite/tree/android-apk-quality/6412)
- [feature-pack/30-useful-features](https://github.com/worstpossibleuserlol/GTA-V-Lite/tree/feature-pack/30-useful-features)

Together, the repository has 24 focused project workstreams. New tool code is integrated into `main`; the branches preserve focused development checkpoints.

## Legal and repository safety

This repository is public. Do not commit GTA V data, RPF archives, executables, extracted libraries, game audio/textures, credentials, signing keys, or private diagnostic reports. A private repository would not itself grant copyright permissions. See [content handling](docs/legal/content-handling.md).

## Contribution rule

Measure first; claim second. Every compatibility claim needs a device model, Android build, ABI, GPU driver, Vulkan feature report, runtime revision, game-data version, test steps, and result. Untested functionality must remain labelled Experimental, Proposed, or Not tested.
