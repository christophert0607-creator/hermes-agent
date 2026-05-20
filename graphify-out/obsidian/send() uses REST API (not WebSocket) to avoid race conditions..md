---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_homeassistant.py"
type: "rationale"
community: "Community 0"
location: "L490"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# send() uses REST API (not WebSocket) to avoid race conditions.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[HomeAssistantAdapter]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[TestSendViaRestApi]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0