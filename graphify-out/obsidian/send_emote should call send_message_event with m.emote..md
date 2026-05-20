---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_matrix.py"
type: "rationale"
community: "Community 0"
location: "L1777"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# send_emote should call send_message_event with m.emote.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[MatrixAdapter]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[ProcessingOutcome]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0