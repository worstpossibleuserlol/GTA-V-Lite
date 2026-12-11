# Native Android Shell Build

This branch adds a real Android Gradle application shell.

## Toolchain
- JDK 17.
- Android Gradle Plugin 9.5.0.
- Gradle 9.6.0.
- Kotlin Android plugin 2.4.10.
- Android SDK Platform 36 (Android 16).
- Minimum SDK 26.

Versions are pinned. Android Gradle Plugin 9.5.0 requires Gradle 9.6.0 according to the official Android compatibility table. Review current official Android and Kotlin compatibility guidance before changing versions:
- https://developer.android.com/build/releases/about-agp
- https://kotlinlang.org/docs/gradle-configure-project.html

## Build
Install JDK 17, Gradle 9.6.0, Android SDK Platform 36, and Build Tools 36.0.0, then run from this branch:
`gradle :app:assembleDebug`

The debug APK is created at:
`app/build/outputs/apk/debug/app-debug.apk`

## Scope and limitations
The app displays Android device properties and project targets. It does not contain or launch GTA V, does not import game data, and does not query detailed Vulkan capabilities. The native Vulkan probe source is separate and is not linked into this app build yet. No physical-device UI test has been recorded yet.
