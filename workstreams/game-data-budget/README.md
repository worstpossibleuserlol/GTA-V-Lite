# Workstream: game-data-budget

## Scope
Audit a future package against the strict 24,000,000,000-byte target while preserving essential Story Mode completeness.

## Dependencies
Requires exact runtime/game build, authorized local data, and a verified asset manifest.

## Acceptance criteria
Byte-exact report, content completeness checks, duplicate audit, omitted-asset documentation, and successful game tests. Target is not considered met by compression estimate alone.

## Rules
- Keep proprietary game data and extracted assets out of Git.
- Record exact commits, versions, devices, and test steps.
- Label untested work honestly; do not claim device support or FPS without evidence.
- Keep this branch focused and merge through review after checks pass.
