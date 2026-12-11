# Benchmark quality gates

The benchmark-quality module adds five utilities: required metadata validation, strict comparability checks, a configurable regression gate, frame-budget calculations, and memory/temperature/frame-time telemetry summaries.

A benchmark comparison is allowed only when device model, Android build, GPU driver, runtime revision, scene, graphics profile, game-data version, and resolution match. Run index and duration may differ. Missing evidence returns an incomplete status instead of a pass.

```sh
python -m tools.performance.benchmark_quality validate-metadata run-metadata.json
python -m tools.performance.benchmark_quality compare baseline.json candidate.json
python -m tools.performance.benchmark_quality frame-budget samples.json --fps 60
python -m tools.performance.benchmark_quality telemetry telemetry.json
```

A 60 FPS target corresponds to about 16.67 ms per frame, but this calculator only evaluates provided measurements. Thresholds are review triggers; they do not certify device safety, sustained performance, or gameplay quality.
