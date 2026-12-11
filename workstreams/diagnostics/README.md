# Workstream: diagnostics

## Scope
Develop structured startup logs, crash stage markers, memory/thermal metrics, and privacy-safe user-exported reports.

## Dependencies
Requires Android shell and capability/runtime event contracts.

## Acceptance criteria
Redaction tests pass; export is opt-in and previewable; diagnostics remain local by default; no proprietary file contents are collected.

## Rules
- Keep proprietary game data and extracted assets out of Git.
- Record exact commits, versions, devices, and test steps.
- Label untested work honestly; do not claim device support or FPS without evidence.
- Keep this branch focused and merge through review after checks pass.
