---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_reactions.py"
type: "rationale"
community: "Community 0"
location: "L175"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# When DISCORD_REACTIONS=false, no reactions should be added.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[ProcessingOutcome]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_reactions_disabled_via_env()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0