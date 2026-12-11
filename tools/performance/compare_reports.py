#!/usr/bin/env python3
"""Compare two reports produced by analyze_frame_times.py."""
from __future__ import annotations
import argparse
import json
from pathlib import Path


def compare(before: dict, after: dict) -> dict:
    metrics = ("mean", "p90", "p95", "p99", "max")
    result = {}
    for metric in metrics:
        old = before.get("frame_time_ms", {}).get(metric)
        new = after.get("frame_time_ms", {}).get(metric)
        if not isinstance(old, (int, float)) or not isinstance(new, (int, float)) or old <= 0:
            result[metric] = {"before_ms": old, "after_ms": new, "change_percent": None}
        else:
            delta = (new - old) / old * 100
            result[metric] = {
                "before_ms": old,
                "after_ms": new,
                "change_percent": round(delta, 2),
                "interpretation": "slower" if delta > 0 else "faster_or_equal" if delta <= 0 else "unknown"
            }
    return {
        "schema_version": 1,
        "before_source": before.get("source"),
        "after_source": after.get("source"),
        "frame_time_comparison": result,
        "warning": "A valid comparison requires the same scene, route, device, driver, runtime, graphics settings, and capture method."
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        a = json.loads(args.before.read_text(encoding="utf-8"))
        b = json.loads(args.after.read_text(encoding="utf-8"))
        report = compare(a, b)
    except (OSError, json.JSONDecodeError) as exc:
        parser.exit(2, f"error: {exc}\n")
    output = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.write_text(output, encoding="utf-8")
    else:
        print(output, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
