package com.worstpossibleuserlol.gtavlite.compat;

/**
 * JNI bridge for the native Vulkan inventory probe.
 *
 * The Android Gradle module is not scaffolded yet. Add this class to that
 * module and load the CMake library when integrating the probe.
 */
public final class VulkanProbe {
    static {
        System.loadLibrary("gta_vulkan_probe");
    }

    private VulkanProbe() {
        // Utility class.
    }

    /**
     * Returns a JSON inventory of visible Vulkan physical devices.
     * A successful inventory is not a renderer or game compatibility test.
     */
    public static native String nativeCollect();
}
