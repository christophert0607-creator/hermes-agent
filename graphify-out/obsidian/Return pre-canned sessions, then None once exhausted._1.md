---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_internal_event_bypass_pairing.py"
type: "rationale"
community: "Community 0"
location: "L27"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Return pre-canned sessions, then None once exhausted.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[_FakeRegistry_1]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0