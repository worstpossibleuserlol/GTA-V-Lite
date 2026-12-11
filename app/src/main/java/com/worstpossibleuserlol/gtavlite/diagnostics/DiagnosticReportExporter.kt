package com.worstpossibleuserlol.gtavlite.diagnostics

import android.content.Context
import android.os.Build
import com.worstpossibleuserlol.gtavlite.compat.DeviceSnapshot
import org.json.JSONArray
import org.json.JSONObject
import java.time.Instant

/**
 * Builds a user-exportable, privacy-minimized diagnostics document.
 *
 * Deliberately excludes Android serials, hardware identifiers, account data,
 * installed-app lists, absolute paths, and document-provider URIs.
 */
object DiagnosticReportExporter {
    fun build(
        context: Context,
        device: DeviceSnapshot,
        thermal: ThermalBudgetSnapshot,
        vulkanJson: String?,
    ): String {
        val appVersion = runCatching {
            @Suppress("DEPRECATION")
            context.packageManager.getPackageInfo(context.packageName, 0).versionName
        }.getOrNull()

        val report = JSONObject()
            .put("schema_version", 1)
            .put("created_at_utc", Instant.now().toString())
            .put("app", JSONObject()
                .put("package", context.packageName)
                .put("version", appVersion ?: "unknown"))
            .put("device", JSONObject()
                .put("manufacturer", device.manufacturer)
                .put("model", device.model)
                .put("device_code", device.deviceCode)
                .put("android_release", device.androidRelease)
                .put("android_sdk", device.sdkInt)
                .put("supported_abis", JSONArray(device.supportedAbis))
                .put("soc_model", device.socModel ?: JSONObject.NULL)
                .put("arm64_v8a_available", device.arm64V8aAvailable)
                .put("total_ram_bytes", device.totalRamBytes ?: JSONObject.NULL)
                .put("available_ram_bytes_at_capture", device.availableRamBytes ?: JSONObject.NULL))
            .put("thermal_memory", JSONObject()
                .put("thermal_status", thermal.thermalStatus ?: JSONObject.NULL)
                .put("thermal_status_label", thermal.thermalStatusLabel)
                .put("process_pss_kb", thermal.processPssKb)
                .put("native_pss_kb", thermal.nativePssKb)
                .put("dalvik_pss_kb", thermal.dalvikPssKb)
                .put("other_pss_kb", thermal.otherPssKb)
                .put("available_ram_bytes", thermal.availableRamBytes ?: JSONObject.NULL)
                .put("low_memory", thermal.lowMemory))
            .put("privacy", JSONObject()
                .put("contains_android_serial", false)
                .put("contains_account_data", false)
                .put("contains_absolute_paths", false)
                .put("contains_game_files", false))

        if (!vulkanJson.isNullOrBlank()) {
            val parsed = runCatching { JSONObject(vulkanJson) }.getOrNull()
            report.put("vulkan_inventory", parsed ?: JSONObject()
                .put("status", "invalid_report")
                .put("note", "The saved Vulkan report could not be parsed."))
        } else {
            report.put("vulkan_inventory", JSONObject()
                .put("status", "not_run")
                .put("note", "Run the Vulkan inventory probe to include device details."))
        }

        report.put("limitations", JSONArray()
            .put("This report is a device inventory, not a game compatibility certification.")
            .put("It does not contain game data, game saves, or account credentials.")
            .put("Thermal and memory values are point-in-time Android process/system readings.")
            .put("Vulkan enumeration does not prove surface presentation, shader, or gameplay support."))

        return report.toString(2) + "\n"
    }
}
