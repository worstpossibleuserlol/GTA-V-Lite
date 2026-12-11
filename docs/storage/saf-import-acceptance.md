# Storage Access Framework Acceptance Criteria

- Use ACTION_OPEN_DOCUMENT_TREE for explicit user-selected folder access.
- Persist only the URI permission actually granted by Android.
- Provide a visible selected-folder label and a clear/reselect action.
- Make folder scans read-only; never rename, patch, delete, or execute imported files.
- Reject symbolic-link/path-traversal cases where the selected provider exposes them.
- Handle permission revocation, provider disconnect, incomplete folders, and cancellation.
- Show estimated file count and byte count before optional copy/staging.
- Do not request broad storage permission without a documented technical need.
- Keep file data on-device; no automatic upload or telemetry.
