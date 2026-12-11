# Diagnostic JSON Redaction Utility

Run:
`python tools/diagnostics/redact_json_report.py raw-report.json --output redacted-report.json`

The utility redacts common sensitive values based on JSON key names, including serials, Android IDs, IMEI, usernames, tokens, passwords, absolute paths, and IP/MAC address fields.

Important limitations:
- It does not inspect arbitrary free-text strings for personal information.
- It does not redact all possible custom field names.
- It does not guarantee that a report is safe to publish.
- Always inspect the output manually before sharing.

Never include game files, save files, or proprietary asset content in diagnostic reports.
