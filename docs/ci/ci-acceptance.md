# CI Acceptance

Required checks for the repository-only toolchain:
- [ ] SHA-256 object-format checkout succeeds.
- [ ] Python source compilation succeeds.
- [ ] Repository-required-file and HTML duplicate-ID checks pass.
- [ ] Unit tests pass.
- [ ] No proprietary game data or secrets are present in tracked paths.

Future Android CI additions must pin toolchain versions and build only the launcher/probe source available to CI. CI success is not physical-device or gameplay certification.
