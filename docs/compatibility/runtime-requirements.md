# Runtime and Build Requirements

## Future runtime prerequisites

The actual requirements will be finalized only after a runtime foundation is selected and tested. The current reference candidate, XHYN V Reborn, documents Android 11 or newer, an ARM64 device, a compatible Vulkan driver, and the user's own compatible GTA V Legacy files. Those requirements belong to that reference project and are not a compatibility promise for GTA V Lite.

Expected checks for this project:
- Android version and arm64-v8a support.
- Vulkan loader and a driver passing the selected renderer's feature checks.
- Adequate RAM and storage measured on the device.
- An exact, compatible game-data revision.
- A stable way to grant access to the local game-data folder.
- Device-specific diagnostics and a supported failure-report path.

## Development computer

Recommended environment:
- Windows, macOS, or Linux workstation.
- Git and a current Android Studio stable release.
- Android SDK command-line tools and platform tools (ADB).
- A supported JDK for the chosen Android Gradle Plugin.
- Android NDK and CMake when native C/C++ modules are introduced.
- Python 3 for repository checks and the current UI prototype.
- Physical ARM64 test devices; emulator-only results are not sufficient for Mali qualification.

## Version pinning

Do not use floating or wildcard dependency versions. Pin the exact versions after the first clean launcher build and record the toolchain in the repository. As of 2026-12-11, Google's NDK downloads page lists NDK r30 as the latest LTS; Android's current AGP reference lists 9.4.1, with Gradle 9.6.0 as the minimum for AGP 9.4. The current Kotlin release page lists Kotlin 2.5.0. These are research references, not a tested project toolchain.

Official references:
- https://developer.android.com/studio
- https://developer.android.com/ndk/downloads
- https://developer.android.com/build/releases/about-agp
- https://kotlinlang.org/docs/releases.html
- https://developer.android.com/develop/ui/compose
