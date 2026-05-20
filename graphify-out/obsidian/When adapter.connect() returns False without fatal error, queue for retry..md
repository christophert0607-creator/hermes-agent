---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_platform_reconnect.py"
type: "rationale"
community: "Community 0"
location: "L72"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# When adapter.connect() returns False without fatal error, queue for retry.

## Connections
- [[.test_failed_platform_queued_on_connect_failure()]] - `rationale_for` [EXTRACTED]
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0