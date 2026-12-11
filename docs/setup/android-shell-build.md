# Native Android Shell Build

This branch contains a real Android Gradle application shell. It has a compatibility overview, on-device Android property snapshot, thermal/memory snapshot, local SAF folder picker and read-only metadata scanner, and a native Vulkan inventory probe.

## Pinned toolchain

- JDK 17.
- Android Gradle Plugin 9.5.0.
- Gradle 9.6.0.
- AGP built-in Kotlin support (do not apply a separate Kotlin Android plugin).
- Android SDK Platform 36 / Build Tools 36.0.0.
- Android NDK r30: 30.0.16248370.
- CMake 3.22.1.
- Minimum SDK 26.
- APK ABI: arm64-v8a.

The Android NDK r30 version is the current LTS listed on the official NDK download page checked December 11, 2026:
https://developer.android.com/ndk/downloads

## Build

Install the pinned JDK, Gradle, Android SDK, NDK, and CMake versions. From the repository root on this branch run:

`gradle :app:assembleDebug`

The debug APK is created at:

`app/build/outputs/apk/debug/app-debug.apk`

GitHub Actions also runs the same debug assembly and uploads the APK as a short-retention workflow artifact.

## Launcher features

- Device snapshot: model, Android version/API, ABIs, RAM, and Android's advertised Vulkan feature flag.
- Thermal snapshot: Android thermal severity, app PSS, native PSS, and low-memory flag.
- Local folder picker: uses Android's document-tree picker and persists read-only folder access.
- Folder metadata scan: counts files/folders and byte totals, supports cancellation, and has bounded depth/entry count.
- Vulkan device probe: native JNI call that enumerates physical devices, API/driver fields, features, limits, memory heaps, queue families, selected format features, and device extensions. Reports are stored privately under app files/diagnostics.

## Scope and limits

The app does not contain or launch GTA V. It does not download game files, patch data, or upload selected folders. Folder scans inspect document metadata only; they do not read file contents.

The Vulkan probe does not create a surface/swapchain, compile shaders, run a renderer, or test game startup. A successful APK build is not proof that the app runs on the Infinix Note Edge or that the Mali-G610 driver meets a future renderer's requirements.

No physical-device gameplay test or 60 FPS result has been recorded.
