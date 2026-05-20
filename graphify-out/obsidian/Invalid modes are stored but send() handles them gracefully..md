---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_reply_mode.py"
type: "rationale"
community: "Community 0"
location: "L85"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Invalid modes are stored but send() handles them gracefully.

## Connections
- [[.test_invalid_mode_stored_as_is()_1]] - `rationale_for` [EXTRACTED]
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0