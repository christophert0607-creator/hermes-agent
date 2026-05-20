---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_slash_commands.py"
type: "rationale"
community: "Community 0"
location: "L125"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# When a message is given, _dispatch_thread_session should be called.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[test_handle_thread_create_slash_dispatches_session_when_message_provided()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0