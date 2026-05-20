---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_internal_event_bypass_pairing.py"
type: "rationale"
community: "Community 0"
location: "L149"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# An internal event with no user_id must not generate a pairing code.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_internal_event_does_not_trigger_pairing()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0