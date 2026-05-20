---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session_model_reset.py"
type: "rationale"
community: "Community 0"
location: "L90"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# /new with no prior model override must not raise.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_new_command_no_override_is_noop()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0