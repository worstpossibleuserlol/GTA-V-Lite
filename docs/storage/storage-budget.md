# Storage Budget and Install Staging

The 24 GB figure is the selected data-package target, not the total free-space requirement for installing or running an Android port.

Measure each component independently:
- APK and native libraries.
- Compressed game-data package, if a future distribution format is legally appropriate.
- Expanded/staged local data, if the importer copies files.
- Shader/pipeline cache.
- User saves and configuration.
- Temporary update/download files, if implemented.

For a copy-based import, free space may need to cover both source data and the app's staged copy at the same time. The final requirement must be computed from actual package behavior, not guessed from the 24 GB target. Prefer direct, user-granted folder access where technically reliable, and never delete the user's source data.
