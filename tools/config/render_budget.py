#!/usr/bin/env python3
"""Resolution, framebuffer, texture-memory, profile-diff, and Vulkan feature estimates."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any

# Block dimensions and bytes per compressed block. Values follow format block geometry.
TEXTURE_FORMATS = {
    "rgba8": (1, 1, 4), "bgra8": (1, 1, 4), "rgb8": (1, 1, 3), "r8": (1, 1, 1),
    "etc2_rgb8": (4, 4, 8), "etc2_rgba8": (4, 4, 16),
    "astc_4x4": (4, 4, 16), "astc_6x6": (6, 6, 16), "astc_8x8": (8, 8, 16),
}


def render_dimensions(width: int, height: int, scale: float) -> dict[str, Any]:
    if not isinstance(width, int) or isinstance(width, bool) or width <= 0:
        raise ValueError("width must be a positive integer")
    if not isinstance(height, int) or isinstance(height, bool) or height <= 0:
        raise ValueError("height must be a positive integer")
    if not isinstance(scale, (int, float)) or isinstance(scale, bool) or not math.isfinite(scale) or not 0.25 <= scale <= 1.0:
        raise ValueError("scale must be between 0.25 and 1.0")
    out_w, out_h = max(1, round(width * scale)), max(1, round(height * scale))
    return {
        "display_dimensions": [width, height], "render_dimensions": [out_w, out_h],
        "scale": scale, "display_pixels": width * height, "render_pixels": out_w * out_h,
        "render_pixel_percent": round((out_w * out_h) / (width * height) * 100, 2),
        "note": "This estimates resolution only; it does not predict frame rate.",
    }


def estimate_framebuffer_bytes(width: int, height: int, scale: float, *,
                               bytes_per_pixel: int = 4,
                               attachment_count: int = 2,
                               buffer_count: int = 3) -> dict[str, Any]:
    dims = render_dimensions(width, height, scale)
    for name, value in (("bytes_per_pixel", bytes_per_pixel),
                        ("attachment_count", attachment_count), ("buffer_count", buffer_count)):
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise ValueError(f"{name} must be a positive integer")
    pixels = dims["render_pixels"]
    total = pixels * bytes_per_pixel * attachment_count * buffer_count
    return {
        **dims, "bytes_per_pixel": bytes_per_pixel, "attachment_count": attachment_count,
        "buffer_count": buffer_count, "estimated_bytes": total,
        "estimated_mib": round(total / (1024 ** 2), 3),
        "note": "Raw attachment estimate only; excludes driver tiling, compression, depth formats, multisampling, and other allocations.",
    }


def estimate_texture_bytes(textures: list[dict[str, Any]]) -> dict[str, Any]:
    if not isinstance(textures, list) or not textures:
        raise ValueError("textures must be a non-empty array")
    details = []
    for index, texture in enumerate(textures):
        if not isinstance(texture, dict):
            raise ValueError(f"texture {index} must be an object")
        width, height = texture.get("width"), texture.get("height")
        fmt, mip_levels = texture.get("format"), texture.get("mip_levels", 1)
        for name, value in (("width", width), ("height", height), ("mip_levels", mip_levels)):
            if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
                raise ValueError(f"texture {index}: {name} must be a positive integer")
        if fmt not in TEXTURE_FORMATS:
            raise ValueError(f"texture {index}: unsupported format {fmt!r}")
        block_w, block_h, bytes_per_block = TEXTURE_FORMATS[fmt]
        w, h, total = width, height, 0
        for _ in range(mip_levels):
            total += math.ceil(w / block_w) * math.ceil(h / block_h) * bytes_per_block
            if w == 1 and h == 1:
                break
            w, h = max(1, w // 2), max(1, h // 2)
        details.append({"index": index, "format": fmt, "bytes_estimate": total})
    total_bytes = sum(item["bytes_estimate"] for item in details)
    return {
        "texture_count": len(details), "textures": details,
        "estimated_bytes": total_bytes, "estimated_mib": round(total_bytes / (1024 ** 2), 3),
        "note": "Estimate excludes driver overhead, alignment, streaming duplicates, and runtime residency behavior.",
    }


def _diff(left: Any, right: Any, prefix: str = "") -> list[dict[str, Any]]:
    if isinstance(left, dict) and isinstance(right, dict):
        changes = []
        for key in sorted(set(left) | set(right)):
            path = f"{prefix}.{key}" if prefix else key
            if key not in left:
                changes.append({"path": path, "before": None, "after": right[key]})
            elif key not in right:
                changes.append({"path": path, "before": left[key], "after": None})
            else:
                changes.extend(_diff(left[key], right[key], path))
        return changes
    if left != right:
        return [{"path": prefix, "before": left, "after": right}]
    return []


def compare_profiles(before: dict[str, Any], after: dict[str, Any]) -> dict[str, Any]:
    return {"schema_version": 1, "change_count": len(_diff(before, after)),
            "changes": _diff(before, after)}


def evaluate_feature_gates(required_features: list[str], device_features: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(required_features, list) or not all(isinstance(x, str) and x for x in required_features):
        raise ValueError("required_features must be a list of non-empty strings")
    if not isinstance(device_features, dict):
        raise ValueError("device_features must be an object")
    missing = sorted(name for name in required_features if name not in device_features)
    unsupported = sorted(name for name in required_features if device_features.get(name) is False)
    invalid = sorted(name for name in required_features
                     if name in device_features and device_features[name] not in {True, False})
    satisfied = sorted(name for name in required_features if device_features.get(name) is True)
    if unsupported:
        status = "blocked_by_unsupported_features"
    elif missing or invalid:
        status = "incomplete"
    else:
        status = "required_features_present"
    return {
        "status": status, "satisfied": satisfied, "unsupported": unsupported,
        "unknown": missing + invalid,
        "note": "Feature inventory is not proof of renderer startup, correct shaders, or game compatibility.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    dims = sub.add_parser("dimensions")
    dims.add_argument("--width", type=int, required=True); dims.add_argument("--height", type=int, required=True); dims.add_argument("--scale", type=float, required=True)
    fb = sub.add_parser("framebuffer")
    fb.add_argument("--width", type=int, required=True); fb.add_argument("--height", type=int, required=True); fb.add_argument("--scale", type=float, required=True)
    tex = sub.add_parser("textures"); tex.add_argument("file", type=Path)
    diff = sub.add_parser("diff-profiles"); diff.add_argument("before", type=Path); diff.add_argument("after", type=Path)
    gates = sub.add_parser("feature-gates"); gates.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "dimensions":
            result = render_dimensions(args.width, args.height, args.scale)
        elif args.command == "framebuffer":
            result = estimate_framebuffer_bytes(args.width, args.height, args.scale)
        elif args.command == "textures":
            result = estimate_texture_bytes(json.loads(args.file.read_text(encoding="utf-8"))["textures"])
        elif args.command == "diff-profiles":
            result = compare_profiles(json.loads(args.before.read_text()), json.loads(args.after.read_text()))
        else:
            value = json.loads(args.file.read_text(encoding="utf-8"))
            result = evaluate_feature_gates(value["required_features"], value["device_features"])
    except (OSError, KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
        parser.exit(2, f"error: {exc}\n")
    print(json.dumps(result, indent=2))
    return 1 if result.get("status") in {"incomplete", "blocked_by_unsupported_features"} else 0


if __name__ == "__main__":
    raise SystemExit(main())
