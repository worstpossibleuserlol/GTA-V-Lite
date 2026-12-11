# Touch Layout JSON Schema

The sample layout is `config/input/default-touch-layout.json`. Coordinates use normalized screen fractions from 0 to 1, not physical pixels. The validator checks shape and ranges:

`python tools/input/validate_touch_layout.py config/input/default-touch-layout.json`

This does not test whether controls overlap, remain reachable behind device safe areas, or feel comfortable on a specific screen. The native UI must add safe-area collision detection, per-aspect-ratio preview, drag/reposition, opacity/size editing, and reset-to-default. Touch layout is a proposed control design only; no GTA V runtime receives these events.
