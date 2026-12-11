# Contributing

## Before changing code

1. Read the compatibility snapshot and architecture documents.
2. Check whether the feature depends on an unselected runtime or renderer.
3. Search for an existing issue or branch workstream.
4. Keep proprietary game data and extracted assets out of Git.

## Change requirements

- Keep changes small and scoped to one workstream.
- Include reproducible test steps.
- Add or update documentation when behavior or requirements change.
- Do not mark a device Supported without physical-device evidence.
- Do not claim an FPS, thermal, storage, or compatibility result without a captured test.
- Include dependency licenses and notices for all new third-party code.
- Keep experimental settings clearly labelled and provide a safe reset path.

## Pull requests

Use the pull-request template. Report what changed, why it changed, what was tested, what was not tested, and any device/runtime versions involved.

## Quality bar

Correctness and reproducibility take priority over feature count. If a feature causes startup failures, data loss, or unstable settings, fix or revert it before adding more features.
