# Workstream: graphics-profiles

## Scope
Define graphics profiles and safe resolution, texture, shadow, reflection, effects, and distance controls.

## Dependencies
Requires renderer capabilities and settings API.

## Acceptance criteria
Only expose supported settings; validate config parsing; provide reset and fallback; report performance change only with physical-device captures.

## Rules
- Keep proprietary game data and extracted assets out of Git.
- Record exact commits, versions, devices, and test steps.
- Label untested work honestly; do not claim device support or FPS without evidence.
- Keep this branch focused and merge through review after checks pass.
