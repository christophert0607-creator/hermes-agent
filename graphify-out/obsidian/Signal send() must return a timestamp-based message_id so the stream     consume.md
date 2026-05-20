---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_signal.py"
type: "rationale"
community: "Community 0"
location: "L717"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Signal send() must return a timestamp-based message_id so the stream     consume

## Connections
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[SignalAdapter]] - `uses` [INFERRED]
- [[TestSignalSendReturnsMessageId]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0