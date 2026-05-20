---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_slash_commands.py"
type: "rationale"
community: "Community 0"
location: "L350"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# isinstance(ch, discord.Thread) → True.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[_FakeThreadChannel]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0