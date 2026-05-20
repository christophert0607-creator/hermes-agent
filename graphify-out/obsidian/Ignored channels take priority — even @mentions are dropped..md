---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_channel_controls.py"
type: "rationale"
community: "Community 0"
location: "L121"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Ignored channels take priority — even @mentions are dropped.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[test_ignored_channel_blocks_even_with_mention()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0