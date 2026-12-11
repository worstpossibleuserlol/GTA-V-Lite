# Renderer Candidate Decision Matrix

No renderer has been selected. Evaluate candidates against the exact runtime API and the target Mali-G610 driver; do not decide from marketing names.

| Candidate path | What must be proven | Current state |
|---|---|---|
| Native Vulkan renderer | Runtime actually issues Vulkan and required features are available | Not established |
| D3D-to-Vulkan translation (e.g. DXVK) | Runtime API/version supported, ARM64 build, extension/format coverage, licensing and integration | Research only |
| Existing Android runtime backend | Source completeness, license, game-version pairing, Mali support, repeatable build | Research only |
| Engine recompilation/source port | Authorized engine source and complete platform abstraction are available | Not established |

## Required evaluation package
- Runtime repository, exact commit, license, and source files available.
- Input graphics API and API version.
- Required Vulkan extensions, formats, limits, descriptor model, synchronization, and shader model.
- ARM64 build instructions and CI evidence.
- Driver-specific workarounds and unsupported features.
- Mali-G610 test report from the exact device/firmware.
- Surface/swapchain and shader smoke tests.
- Render correctness and performance before gameplay.

Never mark a renderer Compatible based only on Vulkan enumeration.
