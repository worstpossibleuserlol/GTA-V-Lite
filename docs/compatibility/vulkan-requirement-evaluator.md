# Vulkan Requirement Evaluator

The tool at `tools/compatibility/evaluate_vulkan_requirements.py` compares a native Vulkan inventory report with a requirement profile supplied by the exact renderer/runtime.

The checked-in `config/renderer/required-vulkan-features.example.json` is intentionally marked `incomplete`. The evaluator refuses to run it until the selected renderer's requirements have been documented and approved.

Run:
`python tools/compatibility/evaluate_vulkan_requirements.py vulkan-report.json renderer-requirements.json --output preflight.json`

Possible results:
- `inventory_requirements_met`: all configured requirements are observed in the inventory only.
- `blocked_by_inventory`: one or more configured inventory requirements failed.
- `incomplete`: one or more required fields were not measured.
- `unknown`: no successful physical-device inventory exists.

This is not a renderer test. It does not create an Android surface, a swapchain, shaders, pipelines, or draw calls. A passing report cannot claim that the selected renderer or GTA V works on the device.
