---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_slash_commands.py"
type: "rationale"
community: "Community 0"
location: "L430"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Setting DISCORD_AUTO_THREAD=false keeps messages in the channel.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[test_auto_thread_can_be_disabled()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0