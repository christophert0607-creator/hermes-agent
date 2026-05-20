---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session_boundary_hooks.py"
type: "rationale"
community: "Community 0"
location: "L79"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# /new must fire on_session_finalize with the OLD session id.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_reset_fires_finalize_hook()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0