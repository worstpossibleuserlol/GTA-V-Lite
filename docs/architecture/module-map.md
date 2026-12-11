# Module Map

| Module | Responsibility | Initial state |
|---|---|---|
| app-shell | Android lifecycle and navigation | Planned |
| capability | Android, ABI, Vulkan, and memory probes | Planned |
| content-manager | Local folder access and manifest validation | Specified |
| runtime-adapter | Launch / stop / health interface | Blocked on runtime choice |
| renderer-adapter | Vulkan / translation integration | Research |
| input | Touch and controller routing | Design |
| audio | Android audio integration | Design |
| diagnostics | Logs, crash stage, frame-time samples | Design |
| packaging | APK metadata and local content package audit | Planned |

Keep each module independently testable. Avoid coupling UI state directly to native engine internals.
