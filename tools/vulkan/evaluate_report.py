#!/usr/bin/env python3
"""Compare a Vulkan probe report with an explicit renderer requirement file.

An empty/incomplete requirement file yields UNKNOWN, never a compatibility pass.
This tool does not certify a renderer or game runtime.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from typing import Any


def evaluate(report: dict[str, Any], requirements: dict[str, Any]) -> dict[str, Any]:
    if report.get("schema_version") != 1:
        raise ValueError("unsupported Vulkan report schema_version")
    if requirements.get("schema_version") != 1:
        raise ValueError("unsupported requirements schema_version")
    devices = report.get("devices")
    if not isinstance(devices, list) or not devices:
        raise ValueError("Vulkan report has no enumerated devices")

    required_extensions = requirements.get("required_extensions", [])
    required_features = requirements.get("required_features", [])
    required_formats = requirements.get("required_formats", [])
    if not all(isinstance(x, str) for x in required_extensions + required_features):
        raise ValueError("required_extensions and required_features must contain strings")
    if not isinstance(required_formats, list) or not all(isinstance(x, dict) for x in required_formats):
        raise ValueError("required_formats must be an array of objects")

    configured = bool(required_extensions or required_features or required_formats)
    results = []
    for device in devices:
        extensions = set(device.get("device_extensions", []))
        features = device.get("features", {})
        formats = {item.get("name"): item for item in device.get("format_features", []) if isinstance(item, dict)}
        missing_extensions = sorted(set(required_extensions) - extensions)
        missing_features = sorted(name for name in required_features if features.get(name) is not True)
        missing_formats = []
        for requirement in required_formats:
            name = requirement.get("name")
            actual = formats.get(name)
            if not isinstance(name, str) or actual is None:
                missing_formats.append(name or "<invalid-format-entry>")
                continue
            required_flags = requirement.get("required_optimal_tiling_flags", 0)
            if not isinstance(required_flags, int) or required_flags < 0:
                raise ValueError(f"invalid optimal-tiling flags requirement for {name}")
            actual_flags = actual.get("optimal_tiling_flags", 0)
            if not isinstance(actual_flags, int) or (actual_flags & required_flags) != required_flags:
                missing_formats.append(name)

        if not configured:
            status = "unknown_no_requirements_defined"
        elif missing_extensions or missing_features or missing_formats:
            status = "requirements_not_met"
        else:
            status = "requirements_met_for_this_probe_only"

        results.append({
            "device_index": device.get("index"),
            "device_name": device.get("name"),
            "status": status,
            "missing_extensions": missing_extensions,
            "missing_features": missing_features,
            "missing_formats": missing_formats,
        })

    return {
        "schema_version": 1,
        "requirements_configured": configured,
        "devices": results,
        "game_runtime_compatibility": "not_determined",
        "warning": "Passing these declared checks does not test Android surfaces, rendering, shaders, game startup, or gameplay."
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("probe_report", type=Path)
    parser.add_argument("requirements", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        report = json.loads(args.probe_report.read_text(encoding="utf-8"))
        requirements = json.loads(args.requirements.read_text(encoding="utf-8"))
        result = evaluate(report, requirements)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
    output = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(output, encoding="utf-8")
    else:
        print(output, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
