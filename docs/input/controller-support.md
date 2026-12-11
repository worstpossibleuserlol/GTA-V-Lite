# Touch and Controller Support

## Touch
Plan for adjustable left/right movement and camera zones, customizable button placement and opacity, safe-area guides and reset-to-default, separate on-foot and vehicle layouts, large hit targets, and an in-app control test page. Do not force the control overlay when a physical controller is active.

## Physical controllers
- Detect Android gamepad devices and report supported axes/buttons.
- Provide a calibration and mapping screen.
- Support pause/resume and reconnect.
- Do not assume every controller uses the same mapping.
- Keep controller testing independent from game-runtime integration.

This is a design plan. No gameplay input bridge is implemented.
