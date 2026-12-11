# Android Audio Focus

Kotlin source: `GameAudioFocus.kt`.

This helper requests and abandons Android audio focus for a future game session. It reports focus changes through a callback; a future runtime integration must decide how to pause, resume, or duck its own audio.

Acceptance checks:
- Focus granted and denied paths.
- Transient loss, permanent loss, and duck/pause events.
- Correct abandon behavior on shutdown and Activity lifecycle transitions.
- No playback thread or audio engine is created by this helper.
- Runtime integration must not hold focus while the app is idle.

No GTA V audio, soundtrack, or voice data is included.
