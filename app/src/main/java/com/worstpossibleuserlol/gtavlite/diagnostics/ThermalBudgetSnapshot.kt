package com.worstpossibleuserlol.gtavlite.diagnostics

import android.app.ActivityManager
import android.content.Context
import android.os.Build
import android.os.Debug
import android.os.PowerManager

/**
 * Point-in-time Android process-memory and thermal-state snapshot.
 *
 * This is not a GPU temperature sensor and does not measure game FPS.
 */
data class ThermalBudgetSnapshot(
    val thermalStatus: Int?,
    val thermalStatusLabel: String,
    val processPssKb: Int,
    val dalvikPssKb: Int,
    val nativePssKb: Int,
    val otherPssKb: Int,
    val availableRamBytes: Long?,
    val lowMemory: Boolean,
) {
    companion object {
        fun collect(context: Context): ThermalBudgetSnapshot {
            val powerManager = context.getSystemService(Context.POWER_SERVICE) as PowerManager
            val activityManager = context.getSystemService(Context.ACTIVITY_SERVICE) as ActivityManager

            val memory = ActivityManager.MemoryInfo()
            activityManager.getMemoryInfo(memory)

            val processMemory = Debug.MemoryInfo()
            Debug.getMemoryInfo(processMemory)

            val thermal = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
                powerManager.currentThermalStatus
            } else {
                null
            }

            return ThermalBudgetSnapshot(
                thermalStatus = thermal,
                thermalStatusLabel = thermal?.let(::thermalLabel) ?: "Unavailable on this Android API",
                processPssKb = processMemory.totalPss,
                dalvikPssKb = processMemory.dalvikPss,
                nativePssKb = processMemory.nativePss,
                otherPssKb = processMemory.otherPss,
                availableRamBytes = memory.availMem.takeIf { it > 0L },
                lowMemory = memory.lowMemory,
            )
        }

        private fun thermalLabel(status: Int): String = when (status) {
            PowerManager.THERMAL_STATUS_NONE -> "None / normal"
            PowerManager.THERMAL_STATUS_LIGHT -> "Light"
            PowerManager.THERMAL_STATUS_MODERATE -> "Moderate"
            PowerManager.THERMAL_STATUS_SEVERE -> "Severe"
            PowerManager.THERMAL_STATUS_CRITICAL -> "Critical"
            PowerManager.THERMAL_STATUS_EMERGENCY -> "Emergency"
            PowerManager.THERMAL_STATUS_SHUTDOWN -> "Shutdown threshold"
            else -> "Unknown status ($status)"
        }
    }
}
