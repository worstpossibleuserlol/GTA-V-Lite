# Threading and Responsiveness

- UI rendering and interaction stay on the Android main thread.
- ADB collection, filesystem scans, hashing, Vulkan discovery, shader work, and future runtime startup run on worker threads.
- Long tasks expose progress, cancellation, and clear failure states.
- Native resources are owned and released by a documented component; avoid passing raw Vulkan handles into UI state.
- Worker callbacks must be lifecycle-aware so a destroyed Activity is not accessed.
- Log stage transitions with timestamps and stable error codes.

No native engine threading integration exists yet; this document defines the intended contract.
