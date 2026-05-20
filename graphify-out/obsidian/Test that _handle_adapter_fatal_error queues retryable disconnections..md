---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_platform_reconnect.py"
type: "rationale"
community: "Community 0"
location: "L342"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Test that _handle_adapter_fatal_error queues retryable disconnections.

## Connections
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[TestRuntimeDisconnectQueuing]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0