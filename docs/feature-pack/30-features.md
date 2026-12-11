# 30 useful engineering features

This feature pack adds 30 distinct repository-side capabilities across six focused branches. Source and unit tests are integrated into `main`; these are engineering tools and evidence workflows, not a GTA V Android runtime or game port.

## Device qualification — `qualification/4521`

1. Normalized Android device-profile validator.
2. Device-report diff that ignores volatile capture timestamps.
3. Fail-closed Android ARM64 + Vulkan inventory assessor.
4. Compatibility-claim evidence linter requiring on-device test context.
5. Multi-device qualification matrix generator.

## Package and storage safety — `storage-safety/7734`

6. SHA-256 package-manifest diff.
7. Package staging/free-space estimator with reserve bytes.
8. Case-folded and Unicode-normalized filename-collision detector.
9. Archive path validator for traversal, absolute, drive-qualified, and duplicate paths.
10. Read-only ZIP catalog review for encrypted entries, oversized files, compression bombs, and unsafe paths.

## Benchmark quality — `benchmark-quality/2186`

11. Benchmark metadata completeness validator.
12. Strict run comparability check across device/build/driver/runtime/scene/profile/data/resolution.
13. P95/P99 frame-time and peak-memory regression gate.
14. Per-target-FPS frame-budget calculator.
15. Temperature, memory, and frame-time telemetry summary with configurable review thresholds.

## Graphics budgets — `render-budget/5309`

16. Render-scale output-resolution and pixel-count estimator.
17. Framebuffer attachment/buffering memory estimator.
18. ETC2/ASTC/uncompressed texture-memory estimator with mip levels.
19. Nested graphics-profile diff.
20. Fail-closed Vulkan feature gate evaluator.

## Android artifact quality — `android-apk-quality/6412`

21. APK ZIP-structure audit.
22. Native library ABI inventory.
23. ELF64/AArch64 machine-identity verification.
24. APK archive traversal and duplicate-entry detection.
25. Artifact size and SHA-256 checksum verification.

## Repository and release quality — `feature-pack/30-useful-features`

26. Internal Markdown-link checker.
27. Public repository file-size, symlink, and proprietary-asset extension scan.
28. Redacted heuristic secret-pattern scan.
29. Release-evidence completeness gate.
30. Declared Python/Gradle dependency inventory.

## Scope and verification

Each group has a test file under `tests/unit/` and a detailed guide near its tool. CI compiles Python sources and runs the entire unit-test suite. These checks do not build an APK, run Vulkan rendering, install the launcher, supply proprietary game files, or establish device/game compatibility.

The Infinix Note Edge / Dimensity 7100 / Mali-G610 MC2 remains an unverified target. 24 GB is a planning target, and 60 FPS remains an experimental ambition, not a measured result.
