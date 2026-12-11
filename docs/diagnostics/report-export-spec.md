# Diagnostic Report Export Specification

Reports are local by default and exported only after explicit user action.

## Include
- App/repository commit and report schema version.
- Android build, ABI, GPU/driver, and Vulkan result where available.
- Startup stage and stable error code.
- Frame-time/memory/thermal values with sampling method.
- Runtime/game-data identifiers only when needed for reproduction.

## Exclude or redact
- ADB serial, Android ID, IMEI, account IDs, tokens, passwords, signing keys.
- Unredacted usernames and absolute storage paths.
- Game files, saves, asset contents, and private file inventories.
- Unnecessary network details.

Show a preview before saving or sharing. Provide a local delete-history action.
