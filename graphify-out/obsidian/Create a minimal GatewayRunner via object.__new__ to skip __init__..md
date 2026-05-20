---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_platform_reconnect.py"
type: "rationale"
community: "Community 0"
location: "L43"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Create a minimal GatewayRunner via object.__new__ to skip __init__.

## Connections
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[_make_runner()_14]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0