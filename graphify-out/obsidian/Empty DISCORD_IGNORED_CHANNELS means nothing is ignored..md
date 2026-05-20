---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_channel_controls.py"
type: "rationale"
community: "Community 0"
location: "L165"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Empty DISCORD_IGNORED_CHANNELS means nothing is ignored.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[test_ignored_channels_empty_string_ignores_nothing()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0