# Launcher UI Screen Specification

## Navigation
- Home: project state, selected device profile, content status, and test-build status.
- Compatibility: Android/ABI/GPU/Vulkan checks with explicit Unknown / Pass / Fail states.
- Game Data: select a local folder, inspect version and size, and view missing-file warnings.
- Graphics: proposed resolution, quality, render-scale, and frame-cap settings.
- Controls: touch-layout and controller configuration.
- Diagnostics: startup stages, logs, frame-time samples, memory, and export controls.
- Settings: language, theme, safe defaults, privacy, and reset.

## UI principles
- Compatibility state must be visible before a launch action.
- Never show a fake Ready state when probes have not run.
- Explain every experimental option and provide a reset.
- Large touch targets, readable type, safe-area handling, and accessible labels.
- Keep advanced settings collapsed until requested.
- Show data import progress, cancellation, and verification results.
- The UI must make clear when a feature is a demo or unavailable.

The browser prototype under ui/prototype is only a layout demonstration and is not connected to Android or the game runtime.
