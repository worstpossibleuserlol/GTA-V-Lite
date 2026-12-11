#!/usr/bin/env python3
"""Validate normalized touch-control layout JSON."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from typing import Any

ALLOWED_KINDS = {"stick", "look_zone", "button"}

def validate_layout(layout: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if not isinstance(layout, dict):
        return ["layout root must be an object"]
    if layout.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if layout.get("coordinate_space") != "normalized_0_to_1":
        errors.append("coordinate_space must be normalized_0_to_1")
    controls = layout.get("controls")
    if not isinstance(controls, list) or not controls:
        return errors + ["controls must be a non-empty array"]
    seen: set[str] = set()
    for index, control in enumerate(controls):
        prefix = f"controls[{index}]"
        if not isinstance(control, dict):
            errors.append(f"{prefix} must be an object")
            continue
        control_id = control.get("id")
        if not isinstance(control_id, str) or not control_id.strip():
            errors.append(f"{prefix}.id must be a non-empty string")
        elif control_id in seen:
            errors.append(f"duplicate control id: {control_id}")
        else:
            seen.add(control_id)
        if control.get("kind") not in ALLOWED_KINDS:
            errors.append(f"{prefix}.kind must be one of {sorted(ALLOWED_KINDS)}")
        for key in ("x", "y"):
            value = control.get(key)
            if not isinstance(value, (int, float)) or isinstance(value, bool) or not 0 <= value <= 1:
                errors.append(f"{prefix}.{key} must be between 0 and 1")
        diameter = control.get("diameter")
        if not isinstance(diameter, (int, float)) or isinstance(diameter, bool) or not 0.03 <= diameter <= 0.6:
            errors.append(f"{prefix}.diameter must be between 0.03 and 0.6")
        opacity = control.get("opacity")
        if not isinstance(opacity, (int, float)) or isinstance(opacity, bool) or not 0 <= opacity <= 1:
            errors.append(f"{prefix}.opacity must be between 0 and 1")
        if control.get("mode") not in {"on_foot", "vehicle", "both"}:
            errors.append(f"{prefix}.mode must be on_foot, vehicle, or both")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("layout", type=Path)
    args = parser.parse_args()
    try:
        layout = json.loads(args.layout.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        parser.exit(2, f"error reading layout: {exc}\n")
    errors = validate_layout(layout)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("Touch layout structure is valid. Actual touch usability is not device-tested.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
