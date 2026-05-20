---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_approve_deny_commands.py"
type: "rationale"
community: "Community 0"
location: "L142"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# resolve_gateway_approval without resolve_all resolves oldest first.

## Connections
- [[.test_resolve_single_pops_oldest_fifo()]] - `rationale_for` [EXTRACTED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0