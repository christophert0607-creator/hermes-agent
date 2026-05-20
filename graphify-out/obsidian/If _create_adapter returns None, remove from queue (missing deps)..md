---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_platform_reconnect.py"
type: "rationale"
community: "Community 0"
location: "L307"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# If _create_adapter returns None, remove from queue (missing deps).

## Connections
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0