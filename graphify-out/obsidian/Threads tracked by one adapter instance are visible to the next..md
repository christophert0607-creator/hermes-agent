---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_thread_persistence.py"
type: "rationale"
community: "Community 0"
location: "L42"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Threads tracked by one adapter instance are visible to the next.

## Connections
- [[.test_threads_survive_restart()]] - `rationale_for` [EXTRACTED]
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0