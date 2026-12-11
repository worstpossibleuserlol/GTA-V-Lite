# Roadmap

## Stage 0 — Repository and developer tooling
- [x] Compatibility-first documentation and device target profile.
- [x] Architecture, lifecycle, threading, error-code, and data-import specifications.
- [x] 24 GB package target and local read-only package auditor.
- [x] ADB device-property report collector.
- [x] Frame-time CSV analyzer and benchmark protocol.
- [x] Native Vulkan physical-device inventory probe source and JNI bridge.
- [x] Browser launcher UI prototype.
- [x] Python unit tests and GitHub Actions validation.
- [x] Workstream branches and acceptance criteria.
- [ ] Build and run native Vulkan probe on the target phone.

## Stage 1 — Device qualification
- [ ] Capture exact Infinix firmware, Android SDK, and ABI.
- [ ] Build/run Vulkan inventory probe on Mali-G610 MC2.
- [ ] Verify Vulkan surface presentation and shader/pipeline creation.
- [ ] Record format support, memory properties, and driver build.
- [ ] Establish frame-time, memory, and thermal baselines.

## Stage 2 — Runtime decision
- [ ] Compare candidate runtime source availability, licenses, and completeness.
- [ ] Select exact game-data edition/build baseline.
- [ ] Build a reproducible ARM64 runtime smoke test.
- [ ] Confirm the renderer's actual API and device feature requirements.

## Stage 3 — Android shell and import
- [ ] Native Android Gradle application and launcher.
- [ ] SAF local folder selection and read-only scanner.
- [ ] Version/integrity validation.
- [ ] Capability screen using real probe output.
- [ ] Local-first diagnostics and redacted export.

## Stage 4 — Rendering, input, and audio
- [ ] Renderer integration and surface/swapchain testing.
- [ ] Touch-control implementation.
- [ ] Physical controller integration.
- [ ] Audio lifecycle and runtime audio bridge.
- [ ] Low graphics profile validated on target device.

## Stage 5 — Gameplay and package qualification
- [ ] Story Mode startup and save/load.
- [ ] Repeatable low-quality gameplay route.
- [ ] Sustained frame-time and thermal evaluation.
- [ ] 24 GB byte-exact package completeness audit.
- [ ] Release checklist and reproducible build.

**Current limit:** no native Android APK, game runtime, playable Story Mode, or game-data package exists yet. A successful repository CI run is not a device-compatibility or game test.
