#!/usr/bin/env python3
"""Redact sensitive-key values from a JSON diagnostics report before sharing."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from typing import Any

SENSITIVE_KEYS = {
    "serial", "serial_number", "adb_serial", "android_id", "imei", "imsi",
    "username", "user_name", "email", "token", "access_token", "refresh_token",
    "password", "secret", "api_key", "private_key", "absolute_path", "full_path",
    "file_path", "home_directory", "fingerprint", "ip_address", "mac_address",
}


def redact(value: Any, key: str | None = None) -> Any:
    if key is not None and key.lower() in SENSITIVE_KEYS:
        return "[REDACTED]"
    if isinstance(value, dict):
        return {k: redact(v, k) for k, v in value.items()}
    if isinstance(value, list):
        return [redact(item) for item in value]
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        source = json.loads(args.input.read_text(encoding="utf-8"))
        result = redact(source)
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    except (OSError, json.JSONDecodeError) as exc:
        parser.exit(2, f"error: {exc}\n")
    print(f"Redacted JSON report written to {args.output}. Review it manually before sharing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
