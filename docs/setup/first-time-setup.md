# First-Time Developer Setup

## Repository and UI preview
1. Clone the repository.
2. Confirm Git working tree is clean.
3. Open ui/prototype/index.html through a local web server.
4. Run the repository checker with Python 3: python scripts/check_repository.py.

## Android toolchain
The native Android application has not been scaffolded yet. When it is added:
1. Install Android Studio stable.
2. Install Android SDK command-line tools and platform tools.
3. Install a JDK supported by the chosen Android Gradle Plugin.
4. Install the pinned Android NDK and CMake version when native modules are added.
5. Accept SDK licenses.
6. Build the launcher before connecting a game runtime.
7. Record exact versions in the toolchain document.

## Physical device
Enable developer options and USB debugging only on a device you control. Connect with ADB, capture model/firmware/ABI, then run a dedicated Vulkan probe before attempting runtime integration.

Do not install an unknown driver package as a compatibility shortcut.
