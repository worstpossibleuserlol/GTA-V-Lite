#!/usr/bin/env python3
"""Collect a privacy-conscious, read-only Android device profile through ADB."""
from __future__ import annotations
import argparse, json, shutil, subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Sequence

PROPERTIES = {
    "manufacturer": "ro.product.manufacturer", "model": "ro.product.model",
    "device": "ro.product.device", "android_release": "ro.build.version.release",
    "android_sdk": "ro.build.version.sdk", "build_id": "ro.build.id",
    "hardware": "ro.hardware", "soc_model": "ro.soc.model",
    "primary_abi": "ro.product.cpu.abi", "abi_list": "ro.product.cpu.abilist",
    "opengl_es_version": "ro.opengles.version",
}

def run_adb(adb: str, serial: str | None, args: Sequence[str], timeout: int = 15) -> str:
    command = [adb] + (["-s", serial] if serial else []) + list(args)
    result = subprocess.run(command, check=False, capture_output=True, text=True, timeout=timeout)
    if result.returncode:
        detail = result.stderr.strip() or result.stdout.strip() or f"exit code {result.returncode}"
        raise RuntimeError(f"ADB command failed ({' '.join(args)}): {detail}")
    return result.stdout.strip()

def collect_report(adb: str = "adb", serial: str | None = None) -> dict:
    if shutil.which(adb) is None and not Path(adb).is_file():
        raise FileNotFoundError(f"ADB executable not found: {adb}")
    raw = run_adb(adb, None, ["devices"])
    online = []
    for line in raw.splitlines()[1:]:
        parts = line.split()
        if len(parts) >= 2 and parts[1] == "device":
            online.append(parts[0])
    if serial is None:
        if len(online) != 1:
            raise RuntimeError(f"Expected exactly one online ADB device; found {len(online)}. Use --serial.")
        selected = online[0]
    else:
        if serial not in online:
            raise RuntimeError("Selected ADB serial is not listed as an online device.")
        selected = serial
    props = {name: run_adb(adb, selected, ["shell", "getprop", key]) for name, key in PROPERTIES.items()}
    abi = [x for x in props.get("abi_list", "").split(",") if x]
    props["abi_list"] = abi
    sdk = props.get("android_sdk", "")
    report = {
        "schema_version": 1, "captured_at": datetime.now(timezone.utc).isoformat(),
        "collection_method": "ADB getprop; read-only", "device_count_online": len(online),
        "device": props,
        "arm64_v8a_available": "arm64-v8a" in abi or props.get("primary_abi") == "arm64-v8a",
        "vulkan": {"status": "not_queried", "note": "Use the native Vulkan probe for physical-device properties, extensions, formats, and limits."},
        "game_runtime": {"status": "not_tested"},
        "privacy": {"adb_serial_saved": False, "android_id_queried": False, "imei_queried": False, "build_fingerprint_queried": False}
    }
    if sdk.isdigit():
        report["device"]["android_sdk"] = int(sdk)
    return report

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--adb", default="adb", help="ADB executable path")
    parser.add_argument("--serial", help="select an online device; serial is not saved in the report")
    parser.add_argument("--output", default="device-compatibility-report.json")
    args = parser.parse_args()
    try:
        report = collect_report(args.adb, args.serial)
        Path(args.output).expanduser().write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    except (OSError, subprocess.TimeoutExpired, RuntimeError) as exc:
        parser.exit(2, f"error: {exc}\n")
    print(f"Saved device report to {args.output}. Vulkan and game runtime remain untested.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
