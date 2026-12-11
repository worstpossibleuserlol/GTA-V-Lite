# Mali-G610 MC2 Validation Checklist

Target tuple: Infinix Note Edge X6887, Dimensity 7100, Mali-G610 MC2, Android 16, arm64-v8a.

## Evidence sequence
- [ ] Record device model, firmware/build ID, Android SDK, and supported ABI list.
- [ ] Query Vulkan physical-device properties and exact GPU driver identity.
- [ ] Record API version, extensions, limits, memory heaps, memory types, and required format features.
- [ ] Create an Android presentation surface and verify swapchain creation.
- [ ] Compile and run a small shader/pipeline test.
- [ ] Test low-memory and device-lost failure handling.
- [ ] Run renderer-only scene without game data.
- [ ] After runtime selection, test one fixed Story Mode route.
- [ ] Repeat cold-start and sustained tests with frame-time percentiles and thermals.

A successful Vulkan query is not game compatibility. Never mark this phone Supported from specs alone.
