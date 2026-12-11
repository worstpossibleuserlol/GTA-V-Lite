# Graphics Translation-Layer Evaluation

Do not add a graphics translation layer until the selected runtime's source/API requirements are known.

## Evaluation fields
- Upstream project and exact commit:
- License and notices:
- Source completeness and buildability for Android ARM64:
- Source graphics API and required DXGI/D3D feature level:
- Vulkan API/extensions/features required:
- Mali-G610 driver evidence:
- Texture formats and image tiling requirements:
- Shader compiler/cache behavior:
- Synchronization and presentation support:
- Known limitations and issue history:
- Reproducible build and test evidence:

## Decision rules
- A renderer that works on Adreno is not automatically supported on Mali.
- Turnip is not a default Mali driver path.
- Start with the OEM Vulkan system driver as the baseline.
- Do not vendor unlicensed binaries or copy code before license review.
- Vulkan device enumeration is not proof that DXVK or the game engine works.
- Reject candidates that cannot be built reproducibly from authorized source.

No renderer has been selected for GTA V Lite.
