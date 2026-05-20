---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_unknown_command.py"
type: "rationale"
community: "Community 0"
location: "L133"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# A real built-in like /status must NOT hit the unknown-command guard.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_known_slash_command_not_flagged_as_unknown()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0