# Android Device Snapshot

Kotlin source: `DeviceSnapshot.kt`.

Collects manufacturer/model/device code, Android version/API, supported ABIs, optional SoC model, RAM totals, and whether Android advertises a Vulkan system feature.

Important: Android's Vulkan feature flag is not the same as successful Vulkan device enumeration. It does not tell us the renderer-required Vulkan extensions/formats, does not prove Mali driver quality, and does not guarantee gameplay. The native Vulkan probe is a separate step.

The snapshot intentionally does not collect Android ID, IMEI, serial number, build fingerprint, or account information.
