---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_approve_deny_commands.py"
type: "rationale"
community: "Community 0"
location: "L397"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# check_all_command_guards returns BLOCKED when denied.

## Connections
- [[.test_blocking_approval_deny()]] - `rationale_for` [EXTRACTED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0