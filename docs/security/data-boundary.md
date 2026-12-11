# Data Boundary

The launcher should treat user-selected game data as opaque, local content.

- Read only what is needed for version/structure validation.
- Never execute files during scanning.
- Never upload files, hashes, filenames, save data, or diagnostic content automatically.
- Keep imports cancellable and avoid deleting or rewriting source data.
- Store app settings and diagnostic reports in app-private storage where appropriate.
- Redact local paths and device identifiers before sharing issue reports.
- Keep secrets and signing material outside the repository.

This is a design requirement; no full security audit has been completed.
