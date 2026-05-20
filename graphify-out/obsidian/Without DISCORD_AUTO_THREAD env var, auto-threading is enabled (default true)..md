---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_slash_commands.py"
type: "rationale"
community: "Community 0"
location: "L404"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Without DISCORD_AUTO_THREAD env var, auto-threading is enabled (default: true).

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[test_auto_thread_enabled_by_default_slash_commands()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0