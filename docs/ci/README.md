# Continuous Integration

The workflow validates the repository structure and parses the browser UI prototype HTML. It does not build the Android app, execute a Vulkan probe, verify the game runtime, or certify physical-device compatibility.

Runs are expected on pushes, pull requests, and manual dispatch. Build/test scope should expand only after native Android modules exist and their toolchain is pinned.
