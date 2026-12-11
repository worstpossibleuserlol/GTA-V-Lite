# Frame-Time Report Comparison

Analyze two CSV captures:
`python tools/performance/analyze_frame_times.py baseline.csv --output baseline.json`
`python tools/performance/analyze_frame_times.py candidate.csv --output candidate.json`

Compare:
`python -m tools.performance.compare_reports baseline.json candidate.json`

Positive frame-time percentage means slower; negative means faster in the measured data. Comparisons are meaningful only when device, firmware, driver, runtime, scene, route, output/render resolution, graphics profile, and measurement method are the same. A lower frame time in one run is not proof of an overall improvement if test conditions changed.
