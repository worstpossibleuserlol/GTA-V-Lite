# Runtime State Machine

Kotlin source: `RuntimeStateMachine.kt`.

The runtime state machine provides an atomic lifecycle gate for future runtime integration:
- unavailable → checking → ready
- ready → starting → running → stopping → ready
- recoverable failure → checking

Invalid transitions are rejected. The state machine is infrastructure only; it does not implement a renderer, load game data, or launch GTA V.
