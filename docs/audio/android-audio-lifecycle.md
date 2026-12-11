# Android Audio Lifecycle

The audio layer must coordinate with Android audio focus and application lifecycle.

- Request audio focus only when playback is expected.
- Pause/duck according to focus-loss events and user settings.
- Release or recreate audio output safely across pause/resume.
- Handle wired/Bluetooth route changes where supported.
- Record actual sample rate, buffer configuration, underruns, and latency.
- Keep engine mixer/backend integration behind the runtime adapter.
- Do not store copyrighted game audio in this repository.

The game audio backend is not selected or integrated yet.
