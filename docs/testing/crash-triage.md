# Crash Triage Procedure

1. Record the exact stage: install, launch, permission, Vulkan discovery, renderer creation, data scan, runtime startup, gameplay, or shutdown.
2. Record the app commit, device model, Android build, ABI, GPU driver, renderer/runtime version, and game-data build.
3. Capture the exception/crash code and the last known successful stage.
4. Remove usernames, serial numbers, absolute paths, tokens, and proprietary file details before sharing logs.
5. Reproduce with the smallest test case possible.
6. Change one variable at a time and retain a known-good baseline.
7. Mark a regression fixed only after the reproduction steps pass again.

Do not collect game file contents or automatically upload diagnostic logs.
