---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_agent_cache.py"
type: "rationale"
community: "Community 1"
location: "L106"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# Second message with same config reuses the cached agent instance.

## Connections
- [[.test_cache_hit_returns_same_agent()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1