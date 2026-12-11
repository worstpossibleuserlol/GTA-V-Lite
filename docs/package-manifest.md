# Package Integrity Manifest

Use `tools/package/manifest.py` for local SHA-256 integrity checks.

Create:
`python -m tools.package.manifest create /path/to/folder --output local-manifest.json`

Verify:
`python -m tools.package.manifest verify /path/to/folder local-manifest.json`

The generated manifest lists relative paths, exact sizes, and SHA-256 values. It can expose a proprietary asset inventory. Store it locally and do not publish it without checking the permissions and implications. A manifest only verifies the files it describes; it does not prove that the package contains every file needed for a playable game.

The tool skips symbolic links and scans read-only.
