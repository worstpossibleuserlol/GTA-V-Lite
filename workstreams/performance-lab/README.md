# Workstream: performance-lab

## Scope
Build repeatable frame-time, memory, thermal, shader-stall, and loading performance qualification.

## Dependencies
Requires runtime and physical device instrumentation.

## Acceptance criteria
Store reproducible test scripts and reports; compare cold/warm and sustained tests; report P50/P90/P95/P99; avoid unsupported FPS promises.

## Rules
- Keep proprietary game data and extracted assets out of Git.
- Record exact commits, versions, devices, and test steps.
- Label untested work honestly; do not claim device support or FPS without evidence.
- Keep this branch focused and merge through review after checks pass.
