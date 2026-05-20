---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_channel_controls.py"
type: "rationale"
community: "Community 0"
location: "L328"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Env vars should take precedence over config.yaml values.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[test_config_env_var_takes_precedence()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0