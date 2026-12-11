#!/usr/bin/env python3
"""Benchmark metadata, frame budget, telemetry, comparability, and regression gates."""
from __future__ import annotations

import argparse
import json
import math
import statistics
from pathlib import Path
from typing import Any

CONTEXT_FIELDS = (
    "device_model", "android_build", "gpu_driver", "runtime_revision",
    "scene_id", "graphics_profile", "game_data_version", "resolution",
)
METRIC_FIELDS = ("p95", "p99")


def validate_metadata(metadata: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for field in CONTEXT_FIELDS:
        value = metadata.get(field)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{field} is required")
    duration = metadata.get("duration_seconds")
    if not isinstance(duration, (int, float)) or isinstance(duration, bool) or not math.isfinite(duration) or duration <= 0:
        errors.append("duration_seconds must be a positive finite number")
    index = metadata.get("run_index")
    if not isinstance(index, int) or isinstance(index, bool) or index < 1:
        errors.append("run_index must be a positive integer")
    return errors


def compare_runs(before: dict[str, Any], after: dict[str, Any]) -> dict[str, Any]:
    metadata_errors = {
        "baseline": validate_metadata(before.get("metadata", {})),
        "candidate": validate_metadata(after.get("metadata", {})),
    }
    if any(metadata_errors.values()):
        return {"status": "incomplete_metadata", "metadata_errors": metadata_errors, "metrics": {}}
    a, b = before["metadata"], after["metadata"]
    mismatches = [field for field in CONTEXT_FIELDS if a.get(field) != b.get(field)]
    if mismatches:
        return {"status": "incomparable", "mismatched_context": mismatches, "metrics": {}}
    metrics: dict[str, Any] = {}
    for metric in METRIC_FIELDS:
        old = before.get("frame_time_ms", {}).get(metric)
        new = after.get("frame_time_ms", {}).get(metric)
        if not all(isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) and x > 0 for x in (old, new)):
            return {"status": "incomplete_metrics", "missing_metric": metric, "metrics": metrics}
        metrics[metric] = {
            "baseline_ms": old, "candidate_ms": new,
            "change_percent": round((new - old) / old * 100, 2),
        }
    old_mem = before.get("memory_mb", {}).get("max")
    new_mem = after.get("memory_mb", {}).get("max")
    if old_mem is not None and new_mem is not None:
        if not all(isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) and x >= 0 for x in (old_mem, new_mem)):
            return {"status": "invalid_metrics", "metrics": metrics}
        metrics["memory_max"] = {
            "baseline_mb": old_mem, "candidate_mb": new_mem,
            "change_percent": 0.0 if old_mem == 0 and new_mem == 0 else (
                None if old_mem == 0 else round((new_mem - old_mem) / old_mem * 100, 2)
            ),
        }
    return {"status": "comparable", "mismatched_context": [], "metrics": metrics}


def regression_gate(comparison: dict[str, Any], *,
                    max_p95_regression_percent: float = 10.0,
                    max_memory_growth_percent: float = 10.0) -> dict[str, Any]:
    if comparison.get("status") != "comparable":
        return {"status": "blocked", "reason": "Runs are not fully comparable; no regression verdict issued."}
    p95 = comparison["metrics"]["p95"]["change_percent"]
    p99 = comparison["metrics"]["p99"]["change_percent"]
    memory = comparison["metrics"].get("memory_max", {}).get("change_percent")
    reasons = []
    if p95 > max_p95_regression_percent: reasons.append("p95 frame time exceeded regression threshold")
    if p99 > max_p95_regression_percent: reasons.append("p99 frame time exceeded regression threshold")
    if memory is not None and memory > max_memory_growth_percent: reasons.append("peak memory growth exceeded threshold")
    return {
        "status": "review_required" if reasons else "within_configured_thresholds",
        "reasons": reasons,
        "thresholds": {
            "max_p95_regression_percent": max_p95_regression_percent,
            "max_memory_growth_percent": max_memory_growth_percent,
        },
        "note": "A threshold pass is not proof of smooth gameplay or a device-wide performance guarantee.",
    }


def frame_budget(frame_times_ms: list[float], target_fps: float) -> dict[str, Any]:
    if not isinstance(target_fps, (int, float)) or isinstance(target_fps, bool) or not math.isfinite(target_fps) or target_fps <= 0:
        raise ValueError("target_fps must be a positive finite number")
    if not frame_times_ms:
        raise ValueError("frame_times_ms must not be empty")
    if any(not isinstance(x, (int, float)) or isinstance(x, bool) or not math.isfinite(x) or x <= 0 for x in frame_times_ms):
        raise ValueError("all frame times must be positive finite numbers")
    budget = 1000.0 / target_fps
    within = sum(x <= budget for x in frame_times_ms)
    mean = statistics.fmean(frame_times_ms)
    return {
        "target_fps": target_fps, "frame_budget_ms": round(budget, 4),
        "sample_count": len(frame_times_ms), "within_budget_count": within,
        "within_budget_percent": round(within / len(frame_times_ms) * 100, 2),
        "mean_frame_time_ms": round(mean, 4),
        "fps_derived_from_mean": round(1000 / mean, 2),
        "note": "Derived from supplied samples; not a device benchmark unless the samples were measured on-device.",
    }


def analyze_telemetry(samples: list[dict[str, Any]], *,
                      temperature_warning_c: float = 42.0,
                      memory_warning_mb: float | None = None) -> dict[str, Any]:
    if not samples:
        raise ValueError("telemetry samples must not be empty")
    temperatures: list[float] = []
    memory: list[float] = []
    frames: list[float] = []
    for index, row in enumerate(samples):
        if not isinstance(row, dict):
            raise ValueError(f"sample {index} must be an object")
        for key, bucket in (("temperature_c", temperatures), ("memory_mb", memory), ("frame_time_ms", frames)):
            value = row.get(key)
            if value is None:
                continue
            if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(value) or value < 0:
                raise ValueError(f"sample {index} has invalid {key}")
            bucket.append(float(value))
    warnings = []
    if temperatures and max(temperatures) >= temperature_warning_c:
        warnings.append("temperature threshold reached")
    if memory_warning_mb is not None and memory and max(memory) >= memory_warning_mb:
        warnings.append("memory threshold reached")
    if frames and sum(x > 33.33 for x in frames) > 0:
        warnings.append("frames over 33.33 ms observed")
    return {
        "schema_version": 1, "sample_count": len(samples),
        "temperature_c": {"samples": len(temperatures), "max": max(temperatures) if temperatures else None},
        "memory_mb": {"samples": len(memory), "max": max(memory) if memory else None},
        "frame_time_ms": {"samples": len(frames), "max": max(frames) if frames else None,
                          "over_33_33ms": sum(x > 33.33 for x in frames)},
        "warnings": warnings, "status": "review_required" if warnings else "no_configured_threshold_exceeded",
        "note": "Thresholds are project review triggers, not medical, thermal-safety, or device-limit certifications.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    meta = sub.add_parser("validate-metadata"); meta.add_argument("file", type=Path)
    compare = sub.add_parser("compare"); compare.add_argument("baseline", type=Path); compare.add_argument("candidate", type=Path)
    budget = sub.add_parser("frame-budget"); budget.add_argument("file", type=Path); budget.add_argument("--fps", type=float, required=True)
    telemetry = sub.add_parser("telemetry"); telemetry.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "validate-metadata":
            value = json.loads(args.file.read_text(encoding="utf-8"))
            errors = validate_metadata(value)
            result = {"valid": not errors, "errors": errors}
        elif args.command == "compare":
            result = compare_runs(json.loads(args.baseline.read_text()), json.loads(args.candidate.read_text()))
        elif args.command == "frame-budget":
            value = json.loads(args.file.read_text(encoding="utf-8"))
            result = frame_budget(value["frame_times_ms"], args.fps)
        else:
            value = json.loads(args.file.read_text(encoding="utf-8"))
            result = analyze_telemetry(value["samples"])
    except (OSError, KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
        parser.exit(2, f"error: {exc}\n")
    print(json.dumps(result, indent=2))
    return 1 if result.get("status") in {"blocked", "incomparable", "incomplete_metrics"} else 0


if __name__ == "__main__":
    raise SystemExit(main())
