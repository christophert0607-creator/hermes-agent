---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session_race_guard.py"
type: "rationale"
community: "Community 0"
location: "L146"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# While the sentinel is set (agent setup in progress), a second     message for th

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_second_message_during_sentinel_queued_not_duplicate()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0