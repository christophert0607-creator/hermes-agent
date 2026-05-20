---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_unauthorized_dm_behavior.py"
type: "rationale"
community: "Community 0"
location: "L211"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# After sending a 'too many requests' rejection, rate limit is recorded     so sub

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_rejection_message_records_rate_limit()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0