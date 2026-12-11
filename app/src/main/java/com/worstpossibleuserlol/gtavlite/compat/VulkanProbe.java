package com.worstpossibleuserlol.gtavlite.compat;

/**
 * JNI bridge for the native Vulkan inventory probe.
 *
 * The result is a device inventory only. It is not a renderer or game test.
 */
public final class VulkanProbe {
    static {
        System.loadLibrary("gta_vulkan_probe");
    }

    private VulkanProbe() {
        // Utility class.
    }

    /** Returns a JSON report from Vulkan physical-device queries. */
    public static native String nativeCollect();
}
