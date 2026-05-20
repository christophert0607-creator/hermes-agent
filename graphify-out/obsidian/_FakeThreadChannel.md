---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_slash_commands.py"
type: "code"
community: "Community 95"
location: "L349"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_95
---

# _FakeThreadChannel

## Connections
- [[.__init__()_95]] - `method` [EXTRACTED]
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[isinstance(ch, discord.Thread) → True.]] - `rationale_for` [EXTRACTED]
- [[test_auto_thread_enabled_by_default_slash_commands()]] - `calls` [INFERRED]
- [[test_auto_thread_skips_threads_and_dms()]] - `calls` [INFERRED]
- [[test_build_slash_event_preserves_thread_context()]] - `calls` [INFERRED]
- [[test_discord_slash_commands.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_95