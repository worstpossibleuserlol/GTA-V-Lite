# Package Audit Tool

The local auditor in tools/file_audit/audit_directory.py reports exact bytes, decimal GB, file count, extension totals, largest files, and optional SHA-256 duplicate candidates.

Run from the repository root:
`python -m tools.file_audit.audit_directory /path/to/local/folder --output package-audit.json`

Optional exact duplicate scan:
`python -m tools.file_audit.audit_directory /path/to/local/folder --hashes --output package-audit.json`

The 24 GB target is 24,000,000,000 bytes (decimal). The tool is read-only with respect to the scanned directory. It skips symbolic links. Reports contain local paths; do not commit or share reports containing proprietary file inventories. Size compliance does not prove that required game content is complete or compatible.
