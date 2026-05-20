---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_internal_event_bypass_pairing.py"
type: "rationale"
community: "Community 0"
location: "L73"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Synthetic completion event must have internal=True.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_notify_on_complete_sets_internal_flag()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0