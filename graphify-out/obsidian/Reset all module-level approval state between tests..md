---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_approve_deny_commands.py"
type: "rationale"
community: "Community 0"
location: "L71"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Reset all module-level approval state between tests.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[_clear_approval_state()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0