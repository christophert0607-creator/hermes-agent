---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_reply_mode.py"
type: "rationale"
community: "Community 0"
location: "L19"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Install a mock discord module when discord.py isn't available.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[_ensure_discord_mock()_2]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0