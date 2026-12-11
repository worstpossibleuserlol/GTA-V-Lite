# Branch Strategy

- main: integrated documentation and code baseline.
- Workstream branches: one focused engineering area per branch.
- Keep changes isolated; avoid combining unrelated renderer, UI, and storage work.
- Numeric suffixes are tracking IDs only and have no technical meaning.
- Every workstream must include scope, dependencies, acceptance criteria, test evidence, and explicit Not-tested items.
- Merge only after checks pass and documentation is updated.
- Do not create branches for proprietary asset collections.

## Branch names
- compatibility/4107
- requirements/5821
- android-runtime/7238
- vulkan-mali/8691
- renderer-dxvk/1946
- storage-import/3075
- game-data-budget/6254
- launcher-ui/9182
- touch-controls/4620
- controller-input/7306
- graphics-profiles/2853
- audio-system/8419
- performance-lab/5267
- diagnostics/6732
- ci-build/1584
- security-licensing/9043
- multiplayer-research/3398
- documentation/6912
