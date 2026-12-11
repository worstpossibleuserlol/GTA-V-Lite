# Performance Qualification Plan

## Goals
- Low graphics as the first proposed preset.
- Dynamic resolution as a possible quality/performance control.
- 60 FPS is an experimental ceiling/goal, not a compatibility promise.
- First priority is stable startup, correct rendering, and no crashes.

## Measurements
Record average FPS and frame-time percentiles (P50/P90/P95/P99), CPU/GPU utilization when available, RAM/native heap/allocation failures, thermal state and clock behavior, shader stalls and cache hits, loading/storage I/O, visual defects, and audio/input timing.

## Test order
1. Verify a stable renderer with a small technical scene.
2. Verify a repeatable in-game scene at low settings.
3. Establish sustainable baseline frame pacing.
4. Test 30 FPS stability before experimenting with 60 FPS.
5. Run a sustained session, then repeat after cooling and cold restart.

Never turn on unsupported driver switches or claim that reporting more VRAM increases physical memory.
