# 24 GB Game-Data Target

## Project target
The user-selected target is a 24 GB game-data package. For repository accounting, define decimal GB as 24,000,000,000 bytes. The target is not yet achieved, measured, or proven feasible.

## What counts
The package manifest must state whether it includes required game data, localized text/fonts, port-specific runtime assets, and optional content.

The APK, shader cache, temporary import staging, logs, and user-created saves must be reported separately unless the packaging design later explicitly includes them.

## Optimization order
1. Audit duplicate/shared resources.
2. Re-encode textures with a format supported by the target device.
3. Generate appropriately sized mip levels and lower-detail variants.
4. Compress audio with measured quality and decode-cost checks.
5. Remove only assets proven unused by the selected runtime and intended Story Mode scope.
6. Measure the final package on disk and verify the package manifest.

Do not remove missions, map regions, characters, or required dialogue merely to hit a number. Do not claim the full game fits in 24 GB until the actual package passes completeness and gameplay tests.

Every package build must report source revision, file count, total bytes, largest files, duplicate candidates, omitted categories, integrity results, and exact final byte count.
