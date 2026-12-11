# Performance CSV Format

The analyzer expects a CSV header containing `frame_time_ms`. Optional columns are `memory_mb` and `temperature_c`.

Example: tools/performance/sample.csv.example

Run:
`python tools/performance/analyze_frame_times.py capture.csv --output report.json`

The script calculates mean/median/P90/P95/P99/max frame time, derived FPS from mean frame time, counts above 16.67 ms and 33.33 ms, and optional memory/temperature summaries. The input must be a real capture from a documented measurement tool. Example rows are synthetic and must not be presented as device results.
