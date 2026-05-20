---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session_model_reset.py"
type: "rationale"
community: "Community 0"
location: "L70"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# /new must remove the session-scoped model override for that session.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_new_command_clears_session_model_override()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0