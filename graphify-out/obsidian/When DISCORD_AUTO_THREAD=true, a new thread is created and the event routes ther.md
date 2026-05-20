---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_slash_commands.py"
type: "rationale"
community: "Community 0"
location: "L376"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# When DISCORD_AUTO_THREAD=true, a new thread is created and the event routes ther

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[test_auto_thread_creates_thread_and_redirects()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0