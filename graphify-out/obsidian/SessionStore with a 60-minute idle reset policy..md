---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_async_memory_flush.py"
type: "rationale"
community: "Community 0"
location: "L21"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# SessionStore with a 60-minute idle reset policy.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionResetPolicy]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]
- [[idle_store()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0