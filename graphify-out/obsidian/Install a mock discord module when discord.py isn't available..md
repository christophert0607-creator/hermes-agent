---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_channel_controls.py"
type: "rationale"
community: "Community 0"
location: "L14"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Install a mock discord module when discord.py isn't available.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[_ensure_discord_mock()_1]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0