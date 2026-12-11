# Android Thermal and Process-Memory Snapshot

Kotlin source: `ThermalBudgetSnapshot.kt`.

The launcher reads Android's current thermal status (where available), app process PSS, Dalvik/native/other PSS breakdowns, available system RAM, and Android's low-memory flag.

Important limitations:
- Thermal status is a system-level throttling indicator, not GPU temperature.
- PSS is a process memory accounting metric, not an exact measure of game memory or GPU memory.
- A single snapshot cannot predict sustained performance.
- The data should be sampled during repeatable test windows and compared with frame-time captures.

Never use thermal status to claim that a device is safe for an unlimited heavy workload. Reduce load or stop a test if Android reports severe/critical thermal conditions.
