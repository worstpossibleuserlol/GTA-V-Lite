# Native Call Contract

Native methods must:
- Return structured results, not crash the process on ordinary capability failures.
- Validate arguments and reject null/unexpected handles.
- Avoid synchronous long work on the UI thread.
- Keep Vulkan handles inside the native component that owns them.
- Pair every successful create with a deterministic destroy path.
- Handle Activity recreation without retaining Activity references.
- Expose progress/cancellation for long-running jobs.
- Include schema version and stable error stage in diagnostic JSON.

JNI integration remains unbuilt until the Android Gradle application is created.
