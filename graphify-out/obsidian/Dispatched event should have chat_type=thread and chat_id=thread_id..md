---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_slash_commands.py"
type: "rationale"
community: "Community 0"
location: "L221"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Dispatched event should have chat_type=thread and chat_id=thread_id.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[test_dispatch_thread_session_builds_thread_event()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0