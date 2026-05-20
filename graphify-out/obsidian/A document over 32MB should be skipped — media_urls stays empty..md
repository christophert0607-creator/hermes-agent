---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_document_handling.py"
type: "rationale"
community: "Community 0"
location: "L231"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# A document over 32MB should be skipped — media_urls stays empty.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0