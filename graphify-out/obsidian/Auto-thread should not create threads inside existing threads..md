---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_slash_commands.py"
type: "rationale"
community: "Community 0"
location: "L454"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Auto-thread should not create threads inside existing threads.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[test_auto_thread_skips_threads_and_dms()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0