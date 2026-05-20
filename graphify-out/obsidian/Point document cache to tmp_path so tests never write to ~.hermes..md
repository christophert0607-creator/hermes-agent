---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_document_handling.py"
type: "rationale"
community: "Community 0"
location: "L89"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Point document cache to tmp_path so tests never write to ~/.hermes.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[_redirect_cache()_2]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0