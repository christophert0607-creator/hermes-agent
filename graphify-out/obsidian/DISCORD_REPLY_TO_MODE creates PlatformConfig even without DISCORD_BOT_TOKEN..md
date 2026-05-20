---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_reply_mode.py"
type: "rationale"
community: "Community 0"
location: "L271"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# DISCORD_REPLY_TO_MODE creates PlatformConfig even without DISCORD_BOT_TOKEN.

## Connections
- [[.test_env_var_creates_platform_config_if_missing()]] - `rationale_for` [EXTRACTED]
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0