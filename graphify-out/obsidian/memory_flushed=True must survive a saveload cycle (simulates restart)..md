---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_async_memory_flush.py"
type: "rationale"
community: "Community 0"
location: "L177"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# memory_flushed=True must survive a save/load cycle (simulates restart).

## Connections
- [[.test_persists_through_save_load()]] - `rationale_for` [EXTRACTED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionResetPolicy]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0