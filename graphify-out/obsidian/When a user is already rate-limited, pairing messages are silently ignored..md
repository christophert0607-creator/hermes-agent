---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_unauthorized_dm_behavior.py"
type: "rationale"
community: "Community 0"
location: "L188"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# When a user is already rate-limited, pairing messages are silently ignored.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_rate_limited_user_gets_no_response()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0