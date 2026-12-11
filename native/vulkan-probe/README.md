# Native Vulkan Inventory Probe

The C++ JNI probe enumerates physical devices and records their core properties, API/driver version fields, basic limits/features, memory heaps, queue families, and device extension names.

## Integration
- Uses Android NDK Vulkan headers and the system Vulkan loader.
- CMake target: gta_vulkan_probe.
- JNI bridge class: com.worstpossibleuserlol.gtavlite.compat.VulkanProbe.
- Native method: VulkanProbe.nativeCollect().

The Android Gradle project is not yet created, so the CMake library has not been built or called. This probe does not create a rendering surface, compile shaders, load game data, or certify renderer/game compatibility. Call the native method from a background thread after integrating the library.
