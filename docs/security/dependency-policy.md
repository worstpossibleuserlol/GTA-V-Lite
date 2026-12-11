# Dependency and Supply-Chain Policy

- Prefer upstream project releases and documented source repositories.
- Pin exact versions or commit hashes; avoid mutable branch heads in release builds.
- Review the license and redistribution conditions before integration.
- Keep original copyright and notice files.
- Track known vulnerabilities and update cadence.
- Do not download executable dependencies at runtime without an explicit security review.
- Verify checksums for downloaded toolchains and build inputs.
- Never commit API tokens, signing keys, credentials, proprietary game assets, or private diagnostic output.
- Make dependency changes small and reproducible; record why each dependency exists.

No runtime engine or renderer dependency has been approved yet.
