# System Architecture

## Proposed layers
1. Android shell — lifecycle, permissions, app settings, navigation, and crash-safe startup.
2. Device capability service — ABI, Android build, Vulkan capabilities, memory, display refresh, and input devices.
3. Local content manager — SAF folder selection, path validation, read-only inspection, version manifest, and integrity checks.
4. Runtime adapter — a narrow interface to a separately selected ARM64 game runtime.
5. Renderer adapter — the renderer or graphics-translation layer required by that runtime.
6. Input layer — touch layout, physical controller discovery, calibration, and remapping.
7. Audio layer — Android audio lifecycle, focus, latency measurement, and supported backend integration.
8. Diagnostics — structured logs, performance samples, crash markers, and privacy-safe export.

## Architecture constraints
- The launcher must work without game data being present.
- Game data is not copied into the repository or APK.
- The importer must never execute or modify source game files.
- Device capability checks must distinguish known, unknown, and unsupported features.
- Game-engine code is not fabricated. The runtime adapter remains unavailable until a legally usable, technically suitable runtime is selected.
- No performance number is presented unless measured on a physical device.

See module-map.md and native-runtime.md.
