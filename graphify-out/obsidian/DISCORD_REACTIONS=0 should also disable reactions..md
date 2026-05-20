---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_reactions.py"
type: "rationale"
community: "Community 0"
location: "L205"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# DISCORD_REACTIONS=0 should also disable reactions.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[ProcessingOutcome]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_reactions_disabled_via_env_zero()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0