---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_reactions.py"
type: "rationale"
community: "Community 0"
location: "L223"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# When DISCORD_REACTIONS is unset, reactions should still work (default: true).

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[ProcessingOutcome]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_reactions_enabled_by_default()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0