# Test Matrix

| Layer | Test target | Required evidence | Current status |
|---|---|---|---|
| Repository | Python tooling and docs | CI logs and unit tests | In progress |
| Android shell | Install, lifecycle, permissions | Physical device log | Not implemented |
| ADB collector | Model/ABI properties | Redacted JSON report | Code added; CI tests pending |
| Vulkan probe | Physical device inventory | JSON report from target phone | Source added; not built |
| Renderer | Surface and shader smoke test | Exact renderer/driver report | Not selected |
| Data import | SAF grant and read-only scan | Instrumentation report | Specified only |
| Package audit | 24 GB byte count | Local file audit JSON | Code added; CI tests pending |
| Gameplay | Story Mode load/save | Reproducible scene report | Blocked on runtime |
| Performance | Sustained fixed route | Frame-time CSV and thermal data | Analyzer added |
