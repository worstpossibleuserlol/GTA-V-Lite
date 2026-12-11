# Diagnostics Report Schema

A future report should contain:
- Report format version.
- Timestamp in UTC.
- App version and source commit.
- Device model and Android build.
- ABI and GPU/driver identity.
- Vulkan API version, enabled extensions, and capability failures.
- Selected runtime and game-data version identifiers.
- Startup stage and error category.
- Frame-time samples and memory measurements when available.
- Redaction status.

Never include game assets, file contents, authentication tokens, account identifiers, or unredacted personal paths. Diagnostic export must be user-initiated and previewable before sharing.
