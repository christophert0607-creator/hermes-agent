---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_document_handling.py"
type: "rationale"
community: "Community 0"
location: "L248"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# A 25MB .zip should be accepted now that Discord documents allow up to 32MB.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0