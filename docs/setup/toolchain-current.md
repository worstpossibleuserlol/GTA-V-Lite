# Toolchain Research Snapshot

Checked on 2026-12-11. This is a version research snapshot, not a working project lockfile.

- Android Gradle Plugin reference: 9.4.1 is listed as current stable by the Android API reference.
- Gradle minimum for AGP 9.4: 9.6.0.
- Kotlin release process: Kotlin 2.5.0 released December 2, 2026.
- Android NDK downloads: r30 is listed as the latest LTS.
- Native C/C++ Android modules require NDK and a native build tool such as CMake.

Before using this set, confirm the official compatibility matrix again and run a clean hello-world Android build. Keep the project on a tested compatible version triplet; do not update Gradle, AGP, Kotlin, and the NDK independently without smoke tests.
