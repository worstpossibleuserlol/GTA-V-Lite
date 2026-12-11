# Vulkan Probe

Future Android-native diagnostic to record:
- GPU vendor/device and driver identity.
- Vulkan API version and extensions.
- Required format features and limits.
- Memory heaps and budgets when exposed.
- Surface creation/presentation result.
- Shader compile result and timing.

The probe must not change drivers or apply tuning automatically. No Vulkan probe is implemented yet.
