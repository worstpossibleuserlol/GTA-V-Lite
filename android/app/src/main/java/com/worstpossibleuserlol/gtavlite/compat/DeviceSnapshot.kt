package com.worstpossibleuserlol.gtavlite.compat

import android.app.ActivityManager
import android.content.Context
import android.content.pm.PackageManager
import android.os.Build

/**
 * Collects non-sensitive Android/device properties for the compatibility screen.
 *
 * This only describes Android's advertised system features. It does not query
 * Vulkan driver extensions or prove that the GTA V runtime is compatible.
 */
data class DeviceSnapshot(
    val manufacturer: String,
    val model: String,
    val deviceCode: String,
    val androidRelease: String,
    val sdkInt: Int,
    val supportedAbis: List<String>,
    val socModel: String?,
    val totalRamBytes: Long?,
    val availableRamBytes: Long?,
    val advertisesVulkan: Boolean,
    val arm64V8aAvailable: Boolean,
) {
    companion object {
        fun collect(context: Context): DeviceSnapshot {
            val activityManager =
                context.getSystemService(Context.ACTIVITY_SERVICE) as ActivityManager
            val memoryInfo = ActivityManager.MemoryInfo().also(activityManager::getMemoryInfo)
            val abis = Build.SUPPORTED_ABIS.toList()
            val hasVulkanFeature =
                context.packageManager.hasSystemFeature("android.hardware.vulkan.level") ||
                    context.packageManager.hasSystemFeature("android.hardware.vulkan.version")

            return DeviceSnapshot(
                manufacturer = Build.MANUFACTURER.orEmpty(),
                model = Build.MODEL.orEmpty(),
                deviceCode = Build.DEVICE.orEmpty(),
                androidRelease = Build.VERSION.RELEASE.orEmpty(),
                sdkInt = Build.VERSION.SDK_INT,
                supportedAbis = abis,
                socModel = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
                    Build.SOC_MODEL.takeIf { it.isNotBlank() }
                } else {
                    null
                },
                totalRamBytes = memoryInfo.totalMem.takeIf { it > 0L },
                availableRamBytes = memoryInfo.availMem.takeIf { it > 0L },
                advertisesVulkan = hasVulkanFeature,
                arm64V8aAvailable = "arm64-v8a" in abis,
            )
        }
    }
}

/**
 * Compatibility states are intentionally conservative. Unknown never maps to
 * supported; a Vulkan system feature flag is not a renderer test.
 */
enum class CompatibilityState {
    SUPPORTED,
    EXPERIMENTAL,
    BLOCKED,
    UNKNOWN,
}
