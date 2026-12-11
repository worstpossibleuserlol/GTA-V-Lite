# Multiplayer Threat Model

Multiplayer is not part of the initial Story Mode qualification target. Any future experiment must document the exact mode and must not call a private/LAN mode Rockstar GTA Online.

Threat areas to assess before implementation:
- Untrusted clients sending malformed or excessive messages.
- Server authority for player state, inventory, and world events.
- Account/session credentials and token storage.
- Replay, spoofing, denial-of-service, and abuse prevention.
- User-generated names/chat and reporting/moderation.
- Privacy, retention, and diagnostic logging.
- Protocol and game-version compatibility.
- Rockstar/platform service terms and intellectual-property boundaries.

No online protocol, authentication flow, or server implementation is included in this workstream.
