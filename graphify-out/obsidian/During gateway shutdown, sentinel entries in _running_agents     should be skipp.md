---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session_race_guard.py"
type: "rationale"
community: "Community 0"
location: "L330"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# During gateway shutdown, sentinel entries in _running_agents     should be skipp

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_shutdown_skips_sentinel()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0