# Native Android Shell Build

This branch adds a real Android Gradle application shell.

## Toolchain
- JDK 17.
- Android Gradle Plugin 9.5.0.
- Gradle 9.6.0.
- AGP built-in Kotlin support (AGP 9.5 default Kotlin Gradle plugin).
- Android SDK Platform 36 (Android 16).
- Minimum SDK 26.

AGP 9.0+ supplies Kotlin support automatically. Do not apply the separate `org.jetbrains.kotlin.android` plugin in this project. The Kotlin JVM target follows the Java `targetCompatibility` setting.

Official references:
- https://developer.android.com/build/releases/about-agp
- https://developer.android.com/build/migrate-to-built-in-kotlin

## Build
Install JDK 17, Gradle 9.6.0, Android SDK Platform 36, and Build Tools 36.0.0, then run from this branch:
`gradle :app:assembleDebug`

The debug APK is created at:
`app/build/outputs/apk/debug/app-debug.apk`

## Scope and limitations
The app displays Android device properties and project targets. It does not contain or launch GTA V, does not import game data, and does not query detailed Vulkan capabilities. The native Vulkan probe source is separate and is not linked into this app build yet. No physical-device UI test has been recorded yet.
