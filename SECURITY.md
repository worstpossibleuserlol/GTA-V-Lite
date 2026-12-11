# Security Policy

## Scope

Report security issues involving the launcher design, file-import handling, native code, build pipeline, dependency configuration, or diagnostic export.

## Reporting

Do not publish credentials, signing keys, private game files, account data, or unredacted device logs in an issue. Open a private vulnerability report through GitHub's Security tab when available. If private reporting is unavailable, contact the repository owner through a verified GitHub channel and share only a minimal, non-sensitive description.

## Handling requirements

- Treat imported game folders as untrusted input.
- Validate paths and file sizes; reject path traversal and unexpected symbolic links.
- Never execute imported files as part of a validation step.
- Do not upload game data or diagnostic bundles automatically.
- Redact usernames, device identifiers, file paths, and tokens from exported logs.
- Keep signing keys and credentials outside Git.
- Pin and review third-party dependencies before adding them.

This policy is a project baseline, not a statement that a security audit has been completed.
