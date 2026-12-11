# Workstream: security-licensing

## Scope
Track repository license, dependency notices, source provenance, file import boundaries, and privacy/security reviews.

## Dependencies
Requires dependency inventory and runtime candidate selection.

## Acceptance criteria
All dependencies have reviewed licenses; no proprietary data/secrets in Git; input/import path validation and diagnostics redaction tested.

## Rules
- Keep proprietary game data and extracted assets out of Git.
- Record exact commits, versions, devices, and test steps.
- Label untested work honestly; do not claim device support or FPS without evidence.
- Keep this branch focused and merge through review after checks pass.
