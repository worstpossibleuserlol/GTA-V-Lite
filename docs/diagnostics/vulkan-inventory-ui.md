# In-App Vulkan Inventory

The launcher exposes a "Run Vulkan device probe" action. It calls the C++ JNI implementation in `native/vulkan-probe` and stores the complete JSON report in the app-private `filesDir/diagnostics` folder.

The inventory includes:
- Vulkan physical-device name and vendor/device identifiers.
- API version and raw driver version.
- Core features and selected limits.
- Memory heaps and memory types.
- Queue-family capabilities.
- Selected format feature flags.
- Device extension names.

## What is not tested

The probe does not create an Android presentation surface or swapchain, compile shaders, create pipelines, draw a frame, load game files, or launch the GTA V runtime. A successful inventory is not a renderer or game compatibility result.

The next renderer milestone is a tiny surface/presentation test and shader/pipeline smoke test against an approved requirement profile for the exact selected renderer version.
