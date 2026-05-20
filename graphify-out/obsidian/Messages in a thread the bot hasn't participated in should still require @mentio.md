---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_free_response.py"
type: "rationale"
community: "Community 0"
location: "L320"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Messages in a thread the bot hasn't participated in should still require @mentio

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[test_discord_unknown_thread_still_requires_mention()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0