# Vulkan Compatibility Checklist

## Device discovery

- [ ] Vulkan loader is available.
- [ ] Physical device is enumerated.
- [ ] Vendor, device, driver, and API version are recorded.
- [ ] Required extensions are present.
- [ ] Required formats and image tiling features are supported.
- [ ] Required descriptor, image-dimension, and memory limits are met.
- [ ] Android surface creation and presentation pass.
- [ ] Shader compilation succeeds on the device.
- [ ] Shader cache can be written, read, and invalidated safely.
- [ ] Device-loss and out-of-memory failures are handled cleanly.

## Mali-specific qualification

Do not install or force an Adreno-specific driver on a Mali device. Start with the device's system Vulkan driver as the baseline. Only evaluate an alternative driver when it explicitly supports the exact GPU and Android build, and when a reversible test plan exists.

Mali compatibility requires real results for the exact Mali-G610 MC2 device/driver combination. A generic Mali label is not enough.

## Evidence record

Capture device model, firmware, driver string, Vulkan version/extensions, tested build, test scene, elapsed time, frame-time distribution, memory readings, and any validation-layer output. Redact personal identifiers before sharing.
