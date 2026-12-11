# Android APK artifact audit

The APK audit provides five checks:

1. Basic APK ZIP structure and required manifest/DEX entries.
2. Safe archive member paths and duplicate-entry detection.
3. Native library ABI inventory.
4. ELF class and machine verification (ARM64/AArch64 is ELF64, little-endian, machine 183).
5. Artifact size and SHA-256 manifest verification.

```sh
python -m tools.android.apk_audit audit app-debug.apk --abi arm64-v8a
python -m tools.android.apk_audit verify-checksum app-debug.apk artifact-manifest.json
```

The utility does not install or execute APKs, decode binary AndroidManifest.xml, verify signing certificates, or check Android 16 KB page alignment. Use Android SDK tools and on-device tests for those checks. A structural pass does not prove the app launches or that any game runtime works.
