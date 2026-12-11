# Test Plan

## Repository tests
- [ ] Required documentation exists.
- [ ] UI prototype HTML parses.
- [ ] JavaScript syntax is checked by a dedicated lint step when configured.
- [ ] No proprietary game files or build outputs are tracked.

## Android app tests (future)
- [ ] Fresh install and update install.
- [ ] Android lifecycle and process recreation.
- [ ] Permission grant, denial, and revocation.
- [ ] SAF folder selection and persisted access.
- [ ] Invalid, incomplete, and inaccessible folder handling.
- [ ] Vulkan device enumeration and surface presentation.
- [ ] Shader compilation, cache write/read, and cache invalidation.
- [ ] Low-memory and device-loss handling.
- [ ] Touch and physical controller input.
- [ ] Audio focus and pause/resume.
- [ ] Diagnostics redaction and export.

## Game integration tests (blocked until runtime is selected)
- [ ] Exact game-data version accepted.
- [ ] Startup to menu.
- [ ] Story Mode load and save.
- [ ] Repeatable scene at low graphics.
- [ ] Sustained thermal session.
- [ ] Cold restart and save persistence.

Record the runtime commit and device configuration with every result. A test not run must remain Not tested.
