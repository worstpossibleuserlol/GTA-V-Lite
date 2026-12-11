# Touch Layout Specification

## Required modes
- On foot: movement, camera/look, jump, crouch, action, interaction, pause.
- Vehicle: steering, throttle/brake, handbrake, camera, entry/exit, pause.
- Menus: directional navigation, confirm, back, and text-entry behavior where supported.

## Configuration
- Independent on-foot and vehicle layouts.
- Move, resize, and adjust opacity of controls.
- Safe-area grid and snap guides.
- Reset to defaults and export/import a user layout.
- Left-handed preset and adjustable split-screen camera/movement zones.

## Reliability
- Touch controls must not capture gestures outside their hit areas.
- Multi-touch must handle simultaneous movement and camera input.
- Pause/resume and orientation changes must not leave stuck virtual buttons.
- Gameplay mapping is blocked until the selected runtime exposes an input contract.
