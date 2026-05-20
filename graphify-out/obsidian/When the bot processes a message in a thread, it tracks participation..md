---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_free_response.py"
type: "rationale"
community: "Community 0"
location: "L352"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# When the bot processes a message in a thread, it tracks participation.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[test_discord_thread_participation_tracked_on_dispatch()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0