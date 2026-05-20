---
source_file: "/home/tsukii0607/.hermes/hermes-agent/gateway/platforms/api_server.py"
type: "rationale"
community: "Community 0"
location: "L220"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Reject overly large request bodies early based on Content-Length.

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]
- [[body_limit_middleware()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0