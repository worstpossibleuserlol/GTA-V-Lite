# Runtime Foundation Review

## XHYN V Reborn
Repository: https://github.com/XHYN-PH/XHYN-V-reborn

Observed status on 2026-12-11:
- GitHub marks the repository as archived on December 6, 2026.
- Its published documentation describes a native ARM64 Android runtime and a DXVK path translating Direct3D 11/DXGI calls to Vulkan.
- The published baseline calls for Android 11+, ARM64, a compatible Vulkan driver, and the user's own compatible GTA V Legacy 1.61 / build 2699 files.
- The project notes that GTA V Enhanced files are not the expected baseline for that build.
- Its release documentation continues to call the build a development preview and warns that physical-device gameplay, GPU compatibility, or multiplayer may remain untested.
- The public repository describes its published code as modification/helper sources; it does not present the entire original game engine as an unrestricted reusable source drop.

## What this means for GTA V Lite
XHYN V Reborn is a technical reference, not a selected upstream. Its archive status means there may be no upstream fixes. Its requirements do not prove the Dimensity 7100 / Mali-G610 MC2 works. Its license and each included component's license must be reviewed before code is reused.

## Decision gate
Before choosing any foundation, document the exact repository and commit, licenses and notices, source availability, ARM64 execution path, Vulkan/driver assumptions, supported game-data version, known issues, device test evidence, and reproducible build process.

Do not fork or copy a project solely because its screenshots show GTA V running on Android.
