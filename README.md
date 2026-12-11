# GTA V Lite — Android Port Research & Development

> Compatibility first. This repository is the engineering foundation for investigating a GTA V Android ARM64 port. It is not a completed port, APK, emulator, or playable build.

## Compatibility snapshot

The first hardware target is the Infinix Note Edge.

| Item | Target | Verification |
|---|---|---|
| SoC | MediaTek Dimensity 7100 | Not tested by this project |
| GPU | Mali-G610 MC2 | Unverified |
| Android | Android 16 | Target reported; app compatibility not tested |
| CPU ABI | ARM64 / arm64-v8a | Target requirement; runtime not tested |
| RAM | 8 GB | Reported; runtime memory use unknown |
| Graphics API | Vulkan-capable system driver | Vulkan version/features not measured |
| Game-data target | 6 GB experimental target | Not packaged or measured |
| Performance goal | 60 FPS experimental | Not measured; not promised |
| Gameplay scope | Story Mode first | Not implemented |

A target is not a support claim. A device is only marked Supported after the compatibility checklist and repeatable gameplay tests pass.

Start with:
- docs/compatibility/README.md
- docs/compatibility/device-matrix.md
- docs/compatibility/runtime-requirements.md
- docs/compatibility/vulkan-checklist.md
- docs/compatibility/game-version.md

## Requirements to run a future build

The final runtime has not been selected or integrated, so there is no runnable GTA V Lite build yet. The current reference candidate documents Android 11+, ARM64, a compatible Vulkan driver, and compatible GTA V Legacy files. Those are reference-project requirements, not a guarantee for this repository or for the Mali-G610.

A future test setup will need:
1. An ARM64 Android device with a Vulkan driver that passes this project's feature checks.
2. A compatible, legally obtained game-data set for the exact runtime version eventually selected.
3. Enough free storage for the data package, installation staging, and shader/cache growth.
4. A development computer with Git, Android Studio, Android SDK, JDK, NDK, CMake, and ADB for native Android work.

## Project direction

- Android-first, ARM64-first.
- Compatibility qualification before feature work.
- Native Android launcher and diagnostics UI.
- Vulkan capability detection before renderer tuning.
- Story Mode is the initial gameplay scope.
- 6 GB is the experimental game-data target, not a measured result or promise.
- Low graphics and dynamic resolution are optimization goals.
- 60 FPS is experimental and must be measured on the actual device.
- No game files, executables, archives, copyrighted audio, or proprietary assets are stored here.

## Current engineering status

| Area | Status |
|---|---|
| Repository structure and documentation | Bootstrap in progress |
| Device compatibility profile | Documented; unverified |
| Runtime foundation selection | Research only |
| Android launcher UI | Responsive browser prototype only |
| Native Android app | Not started |
| Vulkan device probe | Not implemented |
| Game-data importer | Specification only |
| 6 GB package | Target only; no package exists |
| Story Mode | Not implemented |
| GTA Online | Out of scope for initial qualification |
| APK / performance tests | None |

## UI prototype

A responsive browser-only launcher concept is in ui/prototype/. It demonstrates navigation and proposed screens only. It does not access Android hardware, import game files, launch a game, or read real FPS/temperature data. Its cityscape is original project artwork, not a Rockstar in-game screenshot.

Run it from a computer with Python 3:
1. Open a terminal in ui/prototype.
2. Run python -m http.server 8000.
3. Open http://localhost:8000.

## Repository layout

- .github/ — issue templates and repository checks.
- android/ — planned Android launcher and platform integration.
- assets/ — project-owned UI assets and screenshots only.
- config/ — device targets and proposed graphics profiles.
- docs/compatibility/ — device, OS, Vulkan, and game-version qualification.
- docs/architecture/ — module boundaries and runtime architecture.
- docs/storage/ — local import, integrity checks, and the 6 GB target.
- docs/ui/ — screens and interaction requirements.
- docs/testing/ — repeatable test plans and acceptance criteria.
- native/ — planned ARM64 platform, renderer, input, audio, and engine adapter.
- scripts/ and tools/ — repository checks and future diagnostic utilities.
- tests/ — unit, integration, and physical-device test plans.
- third_party/ — dependency inventory and required notices.
- ui/prototype/ — browser-only UI concept and original illustration.
- workstreams/ — branch-specific scopes and acceptance criteria.

## Workstream branches

Focused branches cover compatibility, requirements, Android runtime, Mali/Vulkan, renderer evaluation, storage import, 6 GB packaging, launcher UI, touch controls, controller input, graphics profiles, audio, performance, diagnostics, CI, security/licensing, multiplayer research, and documentation. Numeric suffixes are workstream IDs only.

Use main for the integrated baseline. Merge work only after its acceptance checks pass.

## Game-data and repository safety

This repository is currently public. Do not commit GTA V game data, RPF archives, executables, libraries extracted from the game, game audio, proprietary textures, account credentials, signing keys, or personal diagnostic dumps. The .gitignore is only a guardrail; it does not make a public repository private and does not prevent every accidental upload.

Use docs/legal/content-handling.md. This project does not provide game downloads or circumvention instructions. A user must supply files they are legally entitled to use, subject to the terms that apply.

## Research reference

XHYN-V-reborn is a useful technical reference for a native ARM64 Android runtime and Vulkan translation path. Its repository was archived on December 6, 2026. Its published notes identify Android 11+, ARM64, a compatible Vulkan driver, and GTA V Legacy 1.61 / build 2699 as requirements for that particular project. This does not prove Mali-G610 support, does not make it a drop-in dependency, and does not establish that its full game engine source is available for reuse.

See docs/research/foundation-review.md before adopting code or dependencies.

## Contribution rule

Measure first; claim second. Every compatibility claim needs a device model, Android build, ABI, GPU driver, Vulkan feature report, runtime revision, game-data version, test steps, and result. Untested functionality must remain labelled Experimental, Proposed, or Not tested.
