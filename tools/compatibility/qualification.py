#!/usr/bin/env python3
"""Fail-closed device qualification helpers; inventory is not gameplay certification."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

PROFILE_FIELDS = ("manufacturer", "model", "soc", "gpu", "android_api", "primary_abi", "ram_gb")
CLAIM_FIELDS = ("device", "android_build", "abi", "gpu_driver", "runtime_revision",
                "game_data_version", "test_steps", "result")


def validate_device_profile(profile: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for field in PROFILE_FIELDS:
        value = profile.get(field)
        if value is None or (isinstance(value, str) and not value.strip()):
            errors.append(f"{field} is required")
    for field in ("android_api", "ram_gb"):
        value = profile.get(field)
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
            errors.append(f"{field} must be a positive number")
    if profile.get("primary_abi") not in {"arm64-v8a", "armeabi-v7a", "x86", "x86_64"}:
        errors.append("primary_abi must be a recognized Android ABI")
    if profile.get("qualification_status", "unverified") not in {
        "unverified", "experimental", "partially_verified", "supported", "blocked"
    }:
        errors.append("qualification_status is not recognized")
    return errors


def _flatten(value: Any, prefix: str = "") -> dict[str, Any]:
    result: dict[str, Any] = {}
    if isinstance(value, dict):
        for key, child in value.items():
            path = f"{prefix}.{key}" if prefix else key
            result.update(_flatten(child, path))
    elif isinstance(value, list):
        result[prefix] = value
    else:
        result[prefix] = value
    return result


def compare_device_reports(before: dict[str, Any], after: dict[str, Any]) -> dict[str, Any]:
    """Compare stable report fields; capture timestamps are intentionally ignored."""
    ignored = {"captured_at", "collected_at", "generated_at"}
    left = {k: v for k, v in _flatten(before).items() if k.split(".")[-1] not in ignored}
    right = {k: v for k, v in _flatten(after).items() if k.split(".")[-1] not in ignored}
    keys = sorted(set(left) | set(right))
    return {
        "schema_version": 1,
        "changed": [{"field": k, "before": left.get(k), "after": right.get(k)}
                    for k in keys if left.get(k) != right.get(k)],
        "added_fields": sorted(set(right) - set(left)),
        "removed_fields": sorted(set(left) - set(right)),
    }


def assess_device_inventory(device_report: dict[str, Any], vulkan_result: dict[str, Any]) -> dict[str, Any]:
    """Return an inventory-only status. Missing evidence never becomes a pass."""
    device = device_report.get("device")
    device = device if isinstance(device, dict) else {}
    reasons: list[str] = []
    if device_report.get("arm64_v8a_available") is not True:
        reasons.append("arm64-v8a availability is not confirmed")
    sdk = device.get("android_sdk")
    if not isinstance(sdk, int) or isinstance(sdk, bool):
        reasons.append("Android SDK level is unknown")
    if vulkan_result.get("status") != "inventory_requirements_met":
        reasons.append("Vulkan inventory requirements are not all met")
    status = "inventory_requirements_met" if not reasons else "incomplete_or_blocked"
    return {
        "schema_version": 1,
        "status": status,
        "reasons": reasons,
        "scope": "device and Vulkan inventory only",
        "game_runtime": "not_verified",
        "gameplay": "not_verified",
        "note": "This result is not a compatibility certification or a gameplay/performance claim.",
    }


def validate_compatibility_claim(claim: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for field in CLAIM_FIELDS:
        value = claim.get(field)
        if value is None or value == "" or value == []:
            errors.append(f"{field} is required")
    if claim.get("result") not in {"pass", "fail", "blocked", "not_tested"}:
        errors.append("result must be pass, fail, blocked, or not_tested")
    if claim.get("result") == "pass" and claim.get("measured_on_device") is not True:
        errors.append("a passing compatibility claim must be measured_on_device=true")
    steps = claim.get("test_steps")
    if steps is not None and (not isinstance(steps, list) or not all(isinstance(x, str) and x.strip() for x in steps)):
        errors.append("test_steps must be a non-empty array of strings")
    return errors


def build_device_matrix(profiles: list[dict[str, Any]]) -> dict[str, Any]:
    rows = []
    for profile in profiles:
        errors = validate_device_profile(profile)
        declared = profile.get("qualification_status", "unverified")
        status = declared if not errors else "invalid_profile"
        rows.append({
            "profile_id": profile.get("profile_id", "unnamed"),
            "model": profile.get("model", "unknown"),
            "status": status,
            "profile_errors": errors,
        })
    return {
        "schema_version": 1,
        "device_count": len(rows),
        "devices": rows,
        "note": "Declared statuses are not independently verified by this matrix generator.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path, help="JSON device profile to validate")
    args = parser.parse_args()
    try:
        profile = json.loads(args.profile.read_text(encoding="utf-8"))
        if not isinstance(profile, dict):
            raise ValueError("profile root must be a JSON object")
        errors = validate_device_profile(profile)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
    if errors:
        print(json.dumps({"valid": False, "errors": errors}, indent=2))
        return 1
    print(json.dumps({"valid": True, "profile_id": profile.get("profile_id")}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
