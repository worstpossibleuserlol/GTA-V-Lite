# Compatibility — start here

This project does not assume that ARM64 + Vulkan + Mali automatically means compatible. Compatibility is a chain of checks across Android, CPU ABI, GPU driver, Vulkan features, renderer, game-data revision, memory, and sustained thermals.

## Target device

The initial target is the Infinix Note Edge (X6887), reported as Dimensity 7100, Mali-G610 MC2, Android 16, ARM64, and 8 GB RAM. It is currently Unverified. Its precise Vulkan API version, extension list, driver version, texture-format support, memory budget, and sustained performance have not been captured.

## Qualification order

1. Confirm Android version and arm64-v8a ABI.
2. Query Vulkan loader, physical device, API version, driver properties, extensions, formats, and limits.
3. Create and present a Vulkan surface without loading game assets.
4. Compile a small shader set and verify cache persistence.
5. Test memory allocation and device-loss handling.
6. Validate the selected runtime and exact game-data version.
7. Run a repeatable Story Mode test, recording frame times, RAM, temperature, and crash logs.
8. Repeat after a sustained session and after a cold restart.

## Status vocabulary

- Supported: all required checks pass on a named device/build/runtime combination.
- Experimental: some checks pass, but a material limitation remains.
- Blocked: a reproducible blocker prevents use.
- Not tested: no reliable evidence is available.
- Not applicable: the check does not apply.

Never promote a device based only on a chipset specification or a successful launcher install.
