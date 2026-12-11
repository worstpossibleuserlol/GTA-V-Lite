# Workstream: controller-input

## Scope
Add Android gamepad detection, controller mappings, calibration, reconnect behavior, and input diagnostics.

## Dependencies
Requires Android shell and runtime input contract.

## Acceptance criteria
Test axes/buttons with multiple controllers; show mapped controls; preserve mapping profiles; no claimed in-game controls until runtime integration is verified.

## Rules
- Keep proprietary game data and extracted assets out of Git.
- Record exact commits, versions, devices, and test steps.
- Label untested work honestly; do not claim device support or FPS without evidence.
- Keep this branch focused and merge through review after checks pass.
