# Native Vulkan Inventory Probe

The native probe source is in native/vulkan-probe and the Java JNI bridge is in android/app/src/main/java/com/worstpossibleuserlol/gtavlite/compat/VulkanProbe.java.

It is designed to inventory Vulkan physical devices, reported device/API/driver values, core limits/features, memory heaps, queue-family capabilities, and device extensions. It does not create an Android rendering surface, submit rendering work, compile shaders, load game files, or test the game runtime.

## Build integration
- Add the native CMake module to the Android Gradle project when the application shell is created.
- Link against the Android Vulkan loader and log library using the provided CMake file.
- Add the Java bridge to the Android source set.
- Call nativeCollect() from a background thread; do not block the UI thread.
- Save the report locally and let the user review it before export.

The Android Gradle module is not scaffolded yet, so this native source has not been compiled or run. A successful enumeration is not compatibility certification.
