---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_async_memory_flush.py"
type: "rationale"
community: "Community 0"
location: "L82"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Sessions with active background processes should never expire.

## Connections
- [[.test_active_processes_prevent_expiry()]] - `rationale_for` [EXTRACTED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionResetPolicy]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0