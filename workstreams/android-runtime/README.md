# Workstream: android-runtime

## Scope
Develop the Android application shell, lifecycle, settings, capability screen, local content access, and runtime integration boundary.

## Dependencies
Requires a pinned Android toolchain and runtime adapter contract.

## Acceptance criteria
Clean Android build; install/launch/lifecycle tests; permission denial/revocation tests; app remains usable without game files.

## Rules
- Keep proprietary game data and extracted assets out of Git.
- Record exact commits, versions, devices, and test steps.
- Label untested work honestly; do not claim device support or FPS without evidence.
- Keep this branch focused and merge through review after checks pass.
