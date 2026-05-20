---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_channel_controls.py"
type: "rationale"
community: "Community 0"
location: "L228"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Channels NOT in no_thread_channels still get auto-threading.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[test_normal_channel_still_auto_threads()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0