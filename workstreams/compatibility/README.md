# Workstream: compatibility

## Scope
Qualify the Infinix Note Edge and additional Android devices using repeatable ARM64, Vulkan, memory, renderer, and gameplay evidence.

## Dependencies
Requires a runnable Vulkan probe and a candidate runtime to define exact feature requirements.

## Acceptance criteria
Capture firmware, ABI, GPU driver, Vulkan API/extensions/formats, memory, and test results. Keep device status Unverified until all required checks pass.

## Rules
- Keep proprietary game data and extracted assets out of Git.
- Record exact commits, versions, devices, and test steps.
- Label untested work honestly; do not claim device support or FPS without evidence.
- Keep this branch focused and merge through review after checks pass.
