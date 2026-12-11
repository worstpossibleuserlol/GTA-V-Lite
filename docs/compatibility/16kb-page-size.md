# 16 KB Page-Size Compatibility

The Android app now uses native C++ through the NDK, so its shared libraries need 16 KB page-size compatibility checks. Android's official guidance says native apps should be rebuilt for 16 KB devices; NDK r28+ produces 16 KB ELF alignment by default and AGP 8.5.1+ handles APK packaging alignment by default.

This branch pins NDK r30 and AGP 9.5.0. The alignment checker at `tools/android/check_16kb_alignment.py` verifies:
- Every `.so` file inside `lib/` has all ELF LOAD segment alignments at least 0x4000.
- APK ZIP alignment passes `zipalign -c -P 16 -v 4`.

Run:
`python tools/android/check_16kb_alignment.py app/build/outputs/apk/debug/app-debug.apk --llvm-readelf "$ANDROID_HOME/ndk/30.0.16248370/toolchains/llvm/prebuilt/linux-x86_64/bin/llvm-readelf" --zipalign "$ANDROID_HOME/build-tools/36.0.0/zipalign"`

This is a file-layout verification only. It does not replace installing and exercising the APK on a real 16 KB page-size Android environment. Keep the report with the exact build artifact and toolchain.
