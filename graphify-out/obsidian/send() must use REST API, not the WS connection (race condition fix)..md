---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_homeassistant.py"
type: "rationale"
community: "Community 0"
location: "L564"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# send() must use REST API, not the WS connection (race condition fix).

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[HomeAssistantAdapter]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0