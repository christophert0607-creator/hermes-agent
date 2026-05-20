---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_unknown_command.py"
type: "rationale"
community: "Community 0"
location: "L80"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# A genuinely unknown /foobar should return user-facing guidance, not     silently

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_unknown_slash_command_returns_guidance()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0