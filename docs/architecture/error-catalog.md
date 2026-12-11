# Error Catalog

Use stable machine-readable error codes rather than parsing human-readable messages.

| Code | Meaning | Recovery |
|---|---|---|
| APP-001 | Android ABI is unsupported | Explain required ABI; do not attempt launch |
| GPU-001 | Vulkan loader/device not found | Save diagnostic report; no renderer launch |
| GPU-002 | Required Vulkan feature missing | Mark candidate renderer incompatible |
| GPU-003 | Surface/presentation failed | Capture driver and surface details |
| GPU-004 | Shader/pipeline creation failed | Preserve logs; clear only project cache after user confirmation |
| DATA-001 | User folder permission is unavailable | Ask user to reselect the folder |
| DATA-002 | Required game-data files are missing | Show missing items without changing originals |
| DATA-003 | Game-data build mismatch | Explain the required edition/build |
| DATA-004 | Storage space is insufficient | Report required and available byte counts |
| RT-001 | Runtime foundation unavailable | Keep launch disabled |
| RT-002 | Runtime startup failed | Capture stage and redacted error |
| PERF-001 | Sustained thermal limit detected | Recommend reducing settings or stopping the session |

These codes are proposed; add them to the application only when corresponding detection paths exist.
