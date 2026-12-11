# Package safety and storage planning

This tool group adds five read-only capabilities:

1. Compare two SHA-256 manifests and report added, removed, changed, and unchanged paths.
2. Estimate required free space for a package plus staging multiplier and user-selected reserve.
3. Detect case-folded and Unicode-normalization filename collisions.
4. Reject absolute, drive-qualified, traversal, duplicate, and backslash paths.
5. Inspect ZIP catalogs for traversal, collisions, oversized entries, extreme compression ratios, and encrypted entries.

Examples:

```sh
python -m tools.package.package_safety diff-manifests before.json after.json
python -m tools.package.package_safety space 24000000000 50000000000 --multiplier 1.25
python -m tools.package.package_safety zip-catalog authorized-package.zip
```

ZIP inspection reads central-directory metadata only and never extracts files. The 24 GB target is decimal bytes. Storage estimates are planning aids, not promises about Android storage availability or package completeness.
