---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session_boundary_hooks.py"
type: "rationale"
community: "Community 0"
location: "L119"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Gateway stop() must fire on_session_finalize for each active agent.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_shutdown_fires_finalize_for_active_agents()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0