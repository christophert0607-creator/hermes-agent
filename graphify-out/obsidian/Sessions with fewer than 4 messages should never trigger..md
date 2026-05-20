---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session_hygiene.py"
type: "rationale"
community: "Community 0"
location: "L190"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Sessions with fewer than 4 messages should never trigger.

## Connections
- [[.test_minimum_message_guard()]] - `rationale_for` [EXTRACTED]
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0