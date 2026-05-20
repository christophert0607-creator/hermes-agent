---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_internal_event_bypass_pairing.py"
type: "rationale"
community: "Community 0"
location: "L1"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Tests that internal synthetic events (e.g. background process completion) bypass

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_internal_event_bypass_pairing.py]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0