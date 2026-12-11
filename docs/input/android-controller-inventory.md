# Android Controller Inventory

Kotlin source: `ControllerInventory.kt`.

The helper enumerates connected non-virtual Android input devices exposing GAMEPAD or JOYSTICK sources. It records vendor/product IDs and input-source flags for a controller setup screen.

Next implementation steps:
- Listen for `ACTION_INPUT_DEVICE_ADDED`, `ACTION_INPUT_DEVICE_REMOVED`, and `ACTION_INPUT_DEVICE_CHANGED`.
- Query supported motion ranges and button/key events.
- Offer a calibration screen; do not assume all controllers map identically.
- Store user mappings by a stable, privacy-conscious vendor/product profile with fallback defaults.
- Do not save runtime input-device IDs across reboots.

This inventories controllers only. It does not forward input into a GTA V runtime.
