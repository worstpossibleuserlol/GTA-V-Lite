# Android Gamepad Qualification

Record each controller as a separate profile. Android input devices can expose different button and axis layouts.

## Qualification checklist
- [ ] Detect device name and reported input sources.
- [ ] Enumerate button/key capabilities and motion ranges.
- [ ] Map left/right sticks and triggers with dead-zone calibration.
- [ ] Verify face buttons, shoulders, triggers, D-pad, start/back, and stick clicks.
- [ ] Handle disconnect/reconnect while app is foregrounded.
- [ ] Prevent controller mappings from leaking into touch controls.
- [ ] Allow user remapping and reset.
- [ ] Test with the screen rotated and after Activity recreation.

Do not assume controller labels or mappings without reading Android's input capabilities and testing the physical device.
