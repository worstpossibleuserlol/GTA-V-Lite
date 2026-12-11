# Graphics Profile Validation

Every profile must be capability-gated by the selected renderer. A UI option must not be exposed as functional if the runtime cannot apply it.

## Profile parameters
- Output resolution and internal render scale.
- Texture quality and supported texture formats.
- Shadow quality and shadow-map resolution.
- Reflection quality.
- Effects/post-processing quality.
- World/traffic/pedestrian density and draw distance.
- Frame pacing cap and dynamic-resolution limits.

## Acceptance
- Save and restore settings safely.
- Provide a known-good reset preset.
- Validate unsupported settings gracefully.
- Compare identical test scenes and runtime versions.
- Capture P50/P90/P95/P99 frame times and thermal results.
- Never label a profile 60 FPS until a sustained physical-device run demonstrates it.
