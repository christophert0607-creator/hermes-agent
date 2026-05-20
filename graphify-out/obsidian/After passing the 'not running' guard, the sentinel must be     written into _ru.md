---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session_race_guard.py"
type: "rationale"
community: "Community 0"
location: "L73"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# After passing the 'not running' guard, the sentinel must be     written into _ru

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_sentinel_placed_before_agent_setup()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0