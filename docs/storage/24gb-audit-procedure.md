# 24 GB Audit Procedure

The package target is exactly 24,000,000,000 bytes (decimal GB).

1. Select the local package folder.
2. Run the read-only folder auditor.
3. Record total bytes, file count, extension distribution, and largest files.
4. Optionally run SHA-256 duplicate-candidate detection.
5. Review every omitted asset category and its effect on Story Mode.
6. Validate the exact supported runtime/game build and language.
7. Run required startup, mission, save/load, and repeatable-scene checks.
8. Record the final package hash and byte count locally.

A package below 24 GB is not complete merely because its size is below the target. Do not silently remove map regions, missions, characters, or required dialogue.
