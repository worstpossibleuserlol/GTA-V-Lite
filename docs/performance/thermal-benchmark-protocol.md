# Thermal Benchmark Protocol

For any sustained runtime test, record:
- Device model, firmware, Android build, GPU driver, runtime commit, and exact game-data build.
- Start thermal status and process PSS.
- Fixed test scene and run duration.
- Periodic frame-time samples and thermal status during the session.
- Process PSS and system available RAM at matching timestamps.
- End thermal status and any Android low-memory flag.
- Cool-down duration and repeat-run result.

Do not treat the thermal status as a degree-Celsius temperature. Android exposes a severity state, not necessarily the physical GPU or skin temperature. Compare only runs using the same device/firmware, environment, graphics settings, route, and measurement method.
