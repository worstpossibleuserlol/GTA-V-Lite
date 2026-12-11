# Local Game-Data Import Flow

## Intended user flow
1. User opens the Android app.
2. App explains the required game edition/build and storage space.
3. User selects a local folder through Android's Storage Access Framework.
4. App obtains only the folder access the user grants.
5. A read-only scanner validates expected top-level structure and records a local version/size summary.
6. App shows missing, unexpected, or unreadable entries.
7. User confirms the selected folder.
8. Runtime adapter receives a persisted document-tree URI or a safe app-private staging reference.

## Safety and reliability requirements
- Use Android SAF rather than broad storage access unless a documented technical requirement proves otherwise.
- Do not request unrelated permissions.
- Do not upload or share game files.
- Do not patch, overwrite, or delete original files.
- Defend against path traversal and malformed directory structures.
- Make import cancellable and resumable.
- Verify available storage before any optional copy operation.
- Explain that selecting a folder does not prove game-version compatibility.
- Never bundle proprietary game files in the APK or Git repository.

This is a specification. Native SAF integration has not been implemented.
