#!/usr/bin/env python3
"""Validate proposed graphics profile JSON without assuming renderer support."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from typing import Any

ALLOWED_FPS = {30, 40, 45, 60, 90, 120}


def validate_profile(profile: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if not isinstance(profile, dict):
        return ["profile root must be a JSON object"]
    if not isinstance(profile.get("profile_id"), str) or not profile["profile_id"].strip():
        errors.append("profile_id must be a non-empty string")
    if profile.get("status") not in {"proposed", "experimental", "device_verified"}:
        errors.append("status must be proposed, experimental, or device_verified")
    display = profile.get("display")
    if not isinstance(display, dict):
        errors.append("display must be an object")
    else:
        scale_min = display.get("render_scale_min")
        scale_max = display.get("render_scale_max")
        for name, value in (("render_scale_min", scale_min), ("render_scale_max", scale_max)):
            if not isinstance(value, (int, float)) or isinstance(value, bool) or not 0.25 <= value <= 1.0:
                errors.append(f"display.{name} must be between 0.25 and 1.0")
        if isinstance(scale_min, (int, float)) and isinstance(scale_max, (int, float)) and scale_min > scale_max:
            errors.append("display.render_scale_min must not exceed render_scale_max")
        if not isinstance(display.get("dynamic_resolution"), bool):
            errors.append("display.dynamic_resolution must be a boolean")
    graphics = profile.get("graphics")
    if not isinstance(graphics, dict):
        errors.append("graphics must be an object")
    else:
        for key in ("texture_quality", "shadow_quality", "reflection_quality", "effects_quality", "population_density", "distance_scaling"):
            if graphics.get(key) not in {"very_low", "low", "medium", "high"}:
                errors.append(f"graphics.{key} must be very_low, low, medium, or high")
    pacing = profile.get("frame_pacing")
    if not isinstance(pacing, dict):
        errors.append("frame_pacing must be an object")
    else:
        fps = pacing.get("target_fps")
        if fps not in ALLOWED_FPS:
            errors.append(f"frame_pacing.target_fps must be one of {sorted(ALLOWED_FPS)}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path)
    args = parser.parse_args()
    try:
        profile = json.loads(args.profile.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        parser.exit(2, f"error reading profile: {exc}\n")
    errors = validate_profile(profile)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("Profile structure is valid. Renderer/device support is NOT verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
