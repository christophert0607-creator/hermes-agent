---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_retry_response.py"
type: "rationale"
community: "Community 0"
location: "L26"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# _handle_retry_command must return the inner handler response, not None.

## Connections
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[test_retry_returns_response_not_none()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0