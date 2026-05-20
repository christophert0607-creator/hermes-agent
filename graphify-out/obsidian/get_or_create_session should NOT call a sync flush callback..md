---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_async_memory_flush.py"
type: "rationale"
community: "Community 0"
location: "L116"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# get_or_create_session should NOT call a sync flush callback.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionResetPolicy]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]
- [[TestGetOrCreateSessionNoCallback]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0