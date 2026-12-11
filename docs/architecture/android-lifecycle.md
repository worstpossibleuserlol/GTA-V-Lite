# Android Lifecycle and Runtime Boundary

## Application lifecycle
- Cold start: initialize logging, app configuration, and device capability service only.
- Background/resume: preserve user settings and local folder grant state; pause runtime through its adapter if one is integrated.
- Permission revoked: mark the selected folder unavailable and request a fresh user selection; never silently switch paths.
- Process recreation: restore safe UI state, not native pointers or assumed runtime state.
- Shutdown: request graceful runtime stop, flush only project-owned settings/logs, then release native resources.

## Runtime isolation
The UI talks to a runtime adapter through a small state contract: unavailable, checking, ready, starting, running, stopping, failed. The runtime is not allowed to block the Android UI thread. Every native operation must have timeout/error reporting and a safe cancellation policy.

No runtime adapter or Android lifecycle implementation is currently integrated.
