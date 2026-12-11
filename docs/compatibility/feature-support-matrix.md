# Feature Support Matrix

| Feature | Required proof | Current state |
|---|---|---|
| Android 16 launcher install | Signed APK installed on target | Not built |
| ARM64 execution | Runtime ABI and process inspection | Targeted, not tested |
| Vulkan loader | Successful instance creation | Probe source added; not built |
| Mali-G610 physical-device detection | GPU properties reported by probe | Not tested |
| Required renderer extensions | Compare probe output with renderer requirements | Renderer not selected |
| Vulkan surface presentation | Android surface + swapchain test | Not implemented |
| Shader compilation | Known shader compile and pipeline creation | Not implemented |
| Local data access | SAF grant/revoke and read-only scan | Specified |
| 24 GB package budget | Exact byte audit plus completeness test | Target only |
| Story Mode | Load, save, repeatable scene | Blocked on runtime |
| 60 FPS | Sustained measured frame-time result | Experimental goal only |
| GTA Online | Official service compatibility verification | No support claimed |
