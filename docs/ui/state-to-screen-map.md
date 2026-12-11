# UI State-to-Screen Mapping

The launcher must represent state, not guess readiness.

| Data source | UI screen | Required states |
|---|---|---|
| DeviceSnapshot | Compatibility | Loading, Detected, Unsupported, Unknown, Error |
| Vulkan probe JSON | Compatibility details | Not run, Enumerated, Failed, Partial |
| SAF permission state | Game Data | Not selected, Granted, Revoked, Unreadable |
| Package audit | Game Data | Not scanned, Within target, Over target, Incomplete scan |
| RuntimeStateMachine | Home / Launch | Unavailable, Checking, Ready, Starting, Running, Stopping, Failed |
| Performance capture | Diagnostics | No capture, Capturing, Report ready, Invalid data |

Never show a successful launch action when the runtime adapter is absent. Don't show live FPS or temperature until those values come from a real runtime/device data source.
