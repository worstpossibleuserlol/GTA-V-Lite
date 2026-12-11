#!/usr/bin/env python3
"""Summarize frame-time CSV data without inventing FPS values."""
from __future__ import annotations
import argparse, csv, json, math, statistics
from pathlib import Path

def percentile(values: list[float], percent: float) -> float:
    ordered = sorted(values)
    if not ordered:
        raise ValueError("no frame-time samples found")
    position = (len(ordered) - 1) * percent / 100.0
    low, high = math.floor(position), math.ceil(position)
    return ordered[low] if low == high else ordered[low] + (ordered[high] - ordered[low]) * (position - low)

def analyze_csv(path: Path) -> dict:
    samples: list[float] = []
    memory: list[float] = []
    temperatures: list[float] = []
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or "frame_time_ms" not in reader.fieldnames:
            raise ValueError("CSV must contain a frame_time_ms column")
        for line, row in enumerate(reader, 2):
            try:
                frame = float(row["frame_time_ms"])
            except (TypeError, ValueError):
                raise ValueError(f"invalid frame_time_ms at line {line}") from None
            if not math.isfinite(frame) or frame <= 0:
                raise ValueError(f"frame_time_ms must be finite and positive at line {line}")
            samples.append(frame)
            for key, target in (("memory_mb", memory), ("temperature_c", temperatures)):
                value = row.get(key)
                if value not in (None, ""):
                    try:
                        number = float(value)
                    except ValueError:
                        raise ValueError(f"invalid {key} at line {line}") from None
                    if math.isfinite(number):
                        target.append(number)
    if not samples:
        raise ValueError("CSV contains no frame-time samples")
    avg = statistics.fmean(samples)
    return {
        "schema_version": 1, "source": path.name, "sample_count": len(samples),
        "frame_time_ms": {"mean": round(avg, 4), "median": round(statistics.median(samples), 4),
                          "p90": round(percentile(samples, 90), 4), "p95": round(percentile(samples, 95), 4),
                          "p99": round(percentile(samples, 99), 4), "max": round(max(samples), 4)},
        "derived_fps": {"from_mean_frame_time": round(1000 / avg, 2),
                        "note": "Derived from supplied samples; not a device benchmark by itself."},
        "slow_frames": {"over_16_67ms": sum(x > 16.67 for x in samples),
                        "over_33_33ms": sum(x > 33.33 for x in samples)},
        "memory_mb": {"mean": round(statistics.fmean(memory), 2) if memory else None,
                      "max": round(max(memory), 2) if memory else None},
        "temperature_c": {"mean": round(statistics.fmean(temperatures), 2) if temperatures else None,
                          "max": round(max(temperatures), 2) if temperatures else None},
        "warning": "Results depend on the CSV source, measurement method, and test conditions."
    }

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        report = analyze_csv(args.csv_file)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    text = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
        print(f"Report written to {args.output}")
    else:
        print(text, end="")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
