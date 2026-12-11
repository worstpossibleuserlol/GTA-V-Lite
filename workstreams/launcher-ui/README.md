# Workstream: launcher-ui

## Scope
Build the native Android launcher UI for compatibility, local data, graphics, controls, diagnostics, and settings.

## Dependencies
Requires Android app shell and capability/content API contracts.

## Acceptance criteria
Touch-friendly accessible screens; unknown states are explicit; no fake FPS, fake compatibility success, or nonfunctional launch actions.

## Rules
- Keep proprietary game data and extracted assets out of Git.
- Record exact commits, versions, devices, and test steps.
- Label untested work honestly; do not claim device support or FPS without evidence.
- Keep this branch focused and merge through review after checks pass.
