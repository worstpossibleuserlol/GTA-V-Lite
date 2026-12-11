package com.worstpossibleuserlol.gtavlite.input

import android.view.InputDevice

/**
 * Enumerates Android input devices that advertise gamepad or joystick sources.
 * Device IDs are runtime-local and should not be saved as permanent identities.
 */
data class ControllerInfo(
    val runtimeId: Int,
    val name: String,
    val vendorId: Int,
    val productId: Int,
    val sources: Int,
    val hasGamepadSource: Boolean,
    val hasJoystickSource: Boolean,
)

object ControllerInventory {
    fun connectedControllers(): List<ControllerInfo> =
        InputDevice.getDeviceIds()
            .mapNotNull(InputDevice::getDevice)
            .filter { device ->
                device.isVirtual.not() &&
                    (device.sources and InputDevice.SOURCE_GAMEPAD == InputDevice.SOURCE_GAMEPAD ||
                        device.sources and InputDevice.SOURCE_JOYSTICK == InputDevice.SOURCE_JOYSTICK)
            }
            .map { device ->
                ControllerInfo(
                    runtimeId = device.id,
                    name = device.name.orEmpty(),
                    vendorId = device.vendorId,
                    productId = device.productId,
                    sources = device.sources,
                    hasGamepadSource =
                        device.sources and InputDevice.SOURCE_GAMEPAD == InputDevice.SOURCE_GAMEPAD,
                    hasJoystickSource =
                        device.sources and InputDevice.SOURCE_JOYSTICK == InputDevice.SOURCE_JOYSTICK,
                )
            }
            .sortedBy { it.name.lowercase() }
}
