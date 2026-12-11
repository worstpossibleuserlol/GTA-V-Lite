# Workstream: storage-import

## Scope
Design and implement safe Android Storage Access Framework selection and read-only local data validation.

## Dependencies
Requires a known game-data version schema and Android app shell.

## Acceptance criteria
Folder access is user-granted, cancellable, resumable where appropriate, read-only, path-safe, and does not upload or alter files.

## Rules
- Keep proprietary game data and extracted assets out of Git.
- Record exact commits, versions, devices, and test steps.
- Label untested work honestly; do not claim device support or FPS without evidence.
- Keep this branch focused and merge through review after checks pass.
