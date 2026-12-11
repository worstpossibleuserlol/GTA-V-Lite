# Workstream: vulkan-mali

## Scope
Investigate system Vulkan capabilities and renderer compatibility on Mali-G610 MC2.

## Dependencies
Requires physical-device Vulkan probe and candidate renderer feature list.

## Acceptance criteria
Report GPU/driver/API/extensions/formats/limits; verify surface presentation, shader compilation, memory failure handling; no unsupported driver modifications.

## Rules
- Keep proprietary game data and extracted assets out of Git.
- Record exact commits, versions, devices, and test steps.
- Label untested work honestly; do not claim device support or FPS without evidence.
- Keep this branch focused and merge through review after checks pass.
