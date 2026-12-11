# Device qualification helper

Run `python -m tools.compatibility.qualification device-profile.json` to validate a normalized JSON profile. The same module exposes five reusable operations: profile validation, stable report diffs, fail-closed inventory assessment, compatibility-claim evidence validation, and multi-device matrix generation.

A normalized profile includes `manufacturer`, `model`, `soc`, `gpu`, `android_api`, `primary_abi`, and `ram_gb`. The helper intentionally does not read YAML or infer values from a device name.

The inventory assessor can return `inventory_requirements_met` only when ARM64 and the separately evaluated Vulkan inventory are present. It always labels runtime and gameplay as not verified. A compatibility claim marked pass must state `measured_on_device=true` and carry the device/build/driver/runtime/game-data/test-step evidence.

All functions are local and read-only. Do not publish raw device reports without checking them for private details.
