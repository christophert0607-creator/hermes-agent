---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session_model_reset.py"
type: "rationale"
community: "Community 0"
location: "L103"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# /new must only clear the override for the session that triggered it.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_new_command_only_clears_own_session()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0