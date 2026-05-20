---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_unauthorized_dm_behavior.py"
type: "rationale"
community: "Community 0"
location: "L114"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# The * wildcard should work generically, not just for WhatsApp.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_star_wildcard_works_for_any_platform()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0