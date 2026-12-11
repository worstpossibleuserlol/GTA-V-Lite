# Android Instrumentation and Device Tests

The Android app currently has a CI debug-APK build, but no emulator or physical-device instrumentation suite is claimed as passing.

## Required test groups
- Launch and configuration change: cold start, rotation, process recreation.
- Device snapshot: absent SoC property, ABI variants, RAM query failure.
- Vulkan probe: loader unavailable, no physical device, multiple devices, extension enumeration failure, malformed JSON.
- Storage Access Framework: user cancel, revoked permission, empty folder, large folder, nested folder, provider errors, cancellation, overflow.
- Diagnostics export: no Vulkan report, valid report, malformed report, user cancels export, output stream failure.
- Lifecycle: activity destroyed while scan/probe is running; no UI updates after destruction.
- Large-screen/accessibility: font scaling, TalkBack labels, display cutout, keyboard navigation.

## Device evidence
Every device result must record exact model/firmware, Android API, ABI, GPU/driver, app commit, test case, and outcome. Do not turn a CI build into a claim of physical-device compatibility.
