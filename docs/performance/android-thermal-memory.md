# Android Thermal and Memory Capture

The native Android helper `ThermalBudgetSnapshot.kt` collects:
- Android thermal status severity (where supported).
- App process PSS total and Dalvik/native/other breakdown.
- Available system RAM and Android low-memory flag.

Thermal status is not a Celsius temperature or GPU temperature. PSS is not a precise measure of GPU memory. Combine periodic snapshots with frame-time captures during a repeatable test route; one reading does not establish sustained performance.

The helper is a diagnostic component only. It does not stress-test the device, manipulate thermal settings, or override Android throttling.
