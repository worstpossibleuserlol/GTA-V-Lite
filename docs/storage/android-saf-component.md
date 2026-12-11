# Android SAF Folder Import Component

The native implementation lives at `app/src/main/java/com/worstpossibleuserlol/gtavlite/storage/GameFolderRepository.kt` on this branch.

It persists a user-granted read-only Storage Access Framework tree URI and walks document metadata with an entry/depth limit and a cancellation signal. It does not open file contents, copy or modify files, execute imported content, or upload data.

The native launcher wires this component to the Android document-tree picker. A folder scan reports file/folder count, known total bytes, unknown-size entries, largest files, partial-scan status, and provider errors.

## Important constraints
- The Android document provider may report unknown file sizes.
- The scan may be partial when safety limits are reached or provider errors occur.
- A folder's size does not establish that the expected game edition/build is present.
- A valid folder selection does not prove the future game runtime can load it.
- The application must never silently change, repair, or delete source files.
