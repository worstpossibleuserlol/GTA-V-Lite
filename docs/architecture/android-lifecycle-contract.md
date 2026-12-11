# Android Lifecycle Contract

- Cold start: load settings and initialize diagnostics; do not launch the game automatically.
- Background: stop input forwarding and request runtime pause when a runtime exists.
- Resume: validate that persisted folder access and runtime state remain valid.
- Permission revoked: disable data-dependent actions and request a fresh user grant.
- Process recreation: restore UI/settings state only; never reuse stale native pointers.
- Shutdown: request graceful runtime stop and release owned native resources.
- Heavy scans, Vulkan calls, and runtime startup run off the main thread.
- Every operation reports a stable stage/error code and supports cancellation where safe.

The Android application module is not yet scaffolded; this is the implementation contract.
