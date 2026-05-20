---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_retry_response.py"
type: "rationale"
community: "Community 0"
location: "L49"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# If there is no previous user message, return early with a message.

## Connections
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[test_retry_no_previous_message()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0