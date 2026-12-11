# Workstream: ci-build

## Scope
Maintain repository validation, native Android build automation, test workflow, and release artifact provenance.

## Dependencies
Requires Android Gradle project and pinned toolchain.

## Acceptance criteria
CI runs on pull requests, records toolchain versions, signs no release with committed keys, and clearly labels builds that were not device-tested.

## Rules
- Keep proprietary game data and extracted assets out of Git.
- Record exact commits, versions, devices, and test steps.
- Label untested work honestly; do not claim device support or FPS without evidence.
- Keep this branch focused and merge through review after checks pass.
