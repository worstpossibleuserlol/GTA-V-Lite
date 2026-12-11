#!/usr/bin/env python3
"""Compare a Vulkan inventory report with an explicitly approved renderer profile.

A pass means only that the listed inventory requirements were observed. It does
not test rendering, shader correctness, runtime startup, or GTA V compatibility.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def version_tuple(value: Any) -> tuple[int, int, int] | None:
    if not isinstance(value, dict):
        return None
    fields = (value.get("major"), value.get("minor"), value.get("patch", 0))
    if not all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in fields):
        return None
    return fields


def evaluate(report: dict[str, Any], requirements: dict[str, Any]) -> dict[str, Any]:
    if requirements.get("status") != "approved":
        raise ValueError("renderer requirements must have status='approved'; example/incomplete profiles cannot qualify a device")
    devices = report.get("devices")
    if report.get("status") != "enumerated" or not isinstance(devices, list) or not devices:
        return {
            "schema_version": 1,
            "status": "unknown",
            "reason": "No successfully enumerated Vulkan physical device is present in the report.",
            "missing": [],
            "unknown": ["physical_device_inventory"],
            "note": "This is an inventory preflight, not a renderer or game compatibility test."
        }

    device = devices[0]
    failures: list[str] = []
    unknown: list[str] = []

    actual_version = version_tuple(device.get("api_version"))
    required_version = version_tuple(requirements.get("minimum_api_version"))
    if required_version is not None:
        if actual_version is None:
            unknown.append("api_version")
        elif actual_version < required_version:
            failures.append("api_version")
    else:
        unknown.append("minimum_api_version_not_configured")

    extensions = device.get("device_extensions")
    if device.get("extensions_status") != "enumerated" or not isinstance(extensions, list):
        unknown.append("device_extensions")
    else:
        extension_set = set(x for x in extensions if isinstance(x, str))
        for name in requirements.get("required_extensions", []):
            if name not in extension_set:
                failures.append(f"extension:{name}")

    features = device.get("features")
    if not isinstance(features, dict):
        unknown.append("core_features")
    else:
        for name in requirements.get("required_features", []):
            if name not in features:
                unknown.append(f"feature:{name}")
            elif features[name] is not True:
                failures.append(f"feature:{name}")

    limits = device.get("limits")
    if not isinstance(limits, dict):
        unknown.append("limits")
    else:
        for name, minimum in requirements.get("minimum_limits", {}).items():
            actual = limits.get(name)
            if not isinstance(actual, (int, float)) or isinstance(actual, bool):
                unknown.append(f"limit:{name}")
            elif actual < minimum:
                failures.append(f"limit:{name}")

    formats = device.get("format_features")
    if not isinstance(formats, list):
        unknown.append("format_features")
    else:
        by_name = {item.get("name"): item for item in formats if isinstance(item, dict)}
        for requirement in requirements.get("required_formats", []):
            name = requirement.get("name")
            flags = requirement.get("minimum_optimal_tiling_flags")
            item = by_name.get(name)
            if item is None:
                failures.append(f"format:{name}")
                continue
            actual_flags = item.get("optimal_tiling_flags")
            if not isinstance(actual_flags, int) or not isinstance(flags, int):
                unknown.append(f"format_flags:{name}")
            elif (actual_flags & flags) != flags:
                failures.append(f"format_flags:{name}")

    if failures:
        status = "blocked_by_inventory"
    elif unknown:
        status = "incomplete"
    else:
        status = "inventory_requirements_met"

    return {
        "schema_version": 1,
        "status": status,
        "device_name": device.get("name"),
        "vendor_id": device.get("vendor_id"),
        "device_id": device.get("device_id"),
        "failures": sorted(set(failures)),
        "unknown": sorted(set(unknown)),
        "renderer_profile_id": requirements.get("profile_id"),
        "note": "Inventory requirements only. This does not prove surface presentation, shader compilation, renderer operation, game startup, or gameplay compatibility."
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vulkan_report", type=Path)
    parser.add_argument("renderer_requirements", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        report = json.loads(args.vulkan_report.read_text(encoding="utf-8"))
        requirements = json.loads(args.renderer_requirements.read_text(encoding="utf-8"))
        result = evaluate(report, requirements)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0 if result["status"] == "inventory_requirements_met" else 1


if __name__ == "__main__":
    raise SystemExit(main())
