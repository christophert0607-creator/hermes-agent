---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_internal_event_bypass_pairing.py"
type: "rationale"
community: "Community 0"
location: "L200"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Verify the normal (non-internal) path still triggers pairing for unknown users.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_non_internal_event_without_user_triggers_pairing()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0