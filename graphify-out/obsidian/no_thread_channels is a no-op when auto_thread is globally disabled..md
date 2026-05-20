---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_channel_controls.py"
type: "rationale"
community: "Community 0"
location: "L268"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# no_thread_channels is a no-op when auto_thread is globally disabled.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[test_no_thread_with_auto_thread_disabled_is_noop()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0