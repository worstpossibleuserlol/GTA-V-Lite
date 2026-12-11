# Native Runtime Strategy

A native Android port requires a real ARM64-compatible game runtime. An APK that only displays a launcher is not a port. A Windows x86-64 executable is not made native ARM64 simply by placing it inside an APK.

The runtime research must determine:
- Whether a complete ARM64 game engine implementation exists and is legally usable.
- Whether the engine expects Direct3D, Vulkan, or another rendering API.
- Whether graphics translation is needed and which driver features are required.
- Which proprietary components are unavailable and how the project will avoid redistributing them.
- How game threads, memory allocation, audio, input, save data, and Android lifecycle are integrated.

## Integration rule
Do not copy a reference project's source or binaries until the exact license and notices have been reviewed. If no suitable engine source/runtime is available, keep the project at the launcher/compatibility-research stage rather than inventing a fake gameplay runtime.
