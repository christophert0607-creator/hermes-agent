---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_update_streaming.py"
type: "rationale"
community: "Community 0"
location: "L149"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# When input_fn is provided, it's called instead of input().

## Connections
- [[.test_uses_input_fn_when_provided()]] - `rationale_for` [EXTRACTED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0