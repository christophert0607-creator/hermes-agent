---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session_boundary_hooks.py"
type: "rationale"
community: "Community 0"
location: "L105"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# on_session_finalize must fire before on_session_reset.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_finalize_before_reset()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0