# Mali-G610 MC2 Qualification Plan

## Exact target tuple
- Device: Infinix Note Edge (X6887)
- SoC: MediaTek Dimensity 7100
- GPU: Mali-G610 MC2
- OS: Android 16
- ABI: arm64-v8a
- OEM Vulkan driver: unknown until captured

This target remains Unverified.

## Qualification stages
1. Collect model, firmware, SDK level, hardware properties, and ABI using the ADB report tool.
2. Run the native Vulkan inventory action in the launcher and record physical-device name, vendor/device IDs, API version, raw driver version, extensions, queue families, memory heaps/types, limits, selected features, and format feature flags. The JSON report is stored in the app-private diagnostics folder.
3. Verify required image formats and surface presentation in a future renderer smoke test.
4. Compile representative shaders using the selected runtime/renderer.
5. Exercise allocation failures and device-lost recovery.
6. Run a minimal non-game renderer scene.
7. Only after runtime selection, test a known game-data version and controlled Story Mode route.
8. Repeat cold-start and sustained tests; capture frame-time percentiles, memory, and thermals.

## Status rules
- Vulkan enumeration alone = Vulkan device detected, not game compatible.
- A surface presentation pass = basic display path works, not engine compatible.
- A renderer smoke test = renderer candidate works for that test scene only.
- Gameplay stability = evidence for only the exact device/firmware/driver/runtime/game-build tuple.

Do not force Adreno-only drivers on Mali. Begin with the OEM system driver and preserve a reversible baseline.
