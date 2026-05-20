---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_slash_commands.py"
type: "rationale"
community: "Community 0"
location: "L480"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# discord.auto_thread in config.yaml should be bridged to DISCORD_AUTO_THREAD env

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[test_discord_auto_thread_config_bridge()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0