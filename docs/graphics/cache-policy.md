# Graphics Cache Policy

Shader and pipeline caches must be namespaced by runtime version, driver identity, renderer version, and cache format version. Never reuse a cache across incompatible drivers or renderer versions without a compatibility proof.

Requirements:
- Cache writes are atomic where possible.
- Corrupt caches are detected and safely removed.
- Cache clear is user-accessible.
- Cache size is reported separately from game-data package size.
- Cache failures must not corrupt source game files.
