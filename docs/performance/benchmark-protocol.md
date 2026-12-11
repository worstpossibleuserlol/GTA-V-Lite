# Performance Benchmark Protocol

## Test metadata required
Record device model, firmware, Android build, GPU driver, runtime commit, game-data build, graphics profile, output resolution, render scale, test-scene route, session duration, ambient conditions if known, and measurement method.

## Capture
- Frame time in milliseconds for each sample.
- Average FPS only as a derived value, alongside frame-time percentiles.
- P50, P90, P95, P99, and maximum frame time.
- Number of frames slower than 16.67 ms and 33.33 ms.
- Memory usage and thermal readings where valid.
- Startup/loading duration and shader-cache state.

## Required run modes
1. Cold start after reboot.
2. Warm start with shader cache present.
3. Repeated fixed scene for comparison.
4. Sustained run to observe throttling.
5. Cool-down repeat to check recovery.

Never compare different scenes, driver versions, runtime builds, or frame caps as if they were identical. A 60 FPS cap is not a 60 FPS result. Prefer a stable 30 FPS baseline before testing higher targets.
