---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_document_handling.py"
type: "rationale"
community: "Community 0"
location: "L371"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Image attachments should still go through the image path, not the document path.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0