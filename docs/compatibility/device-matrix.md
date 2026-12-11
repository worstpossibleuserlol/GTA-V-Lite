# Device Compatibility Matrix

| Device | SoC | GPU | Android | ABI | RAM | Status |
|---|---|---|---|---|---:|---|
| Infinix Note Edge (X6887) | Dimensity 7100 | Mali-G610 MC2 | 16 | arm64-v8a target | 8 GB reported | Unverified |

## Required evidence before changing status

- Device model and firmware build.
- ABI list from Android.
- GPU vendor, renderer, driver build, and Vulkan API version.
- Vulkan extension and format report.
- Available device/shared memory budget.
- Runtime commit and game-data version.
- Startup result, repeatable gameplay scene, frame-time percentiles, memory use, and thermal behavior.
- Cold-start and sustained-session results.

Do not extrapolate test results from a different Mali GPU, another MediaTek SoC, or an Adreno device. Maintain one report per exact model/firmware/driver combination.
