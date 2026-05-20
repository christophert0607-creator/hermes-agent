---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_memory_user_id.py"
type: "rationale"
community: "Community 5"
location: "L140"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_5
---

# When user_id is passed via kwargs, it should override the config default.

## Connections
- [[.test_gateway_user_id_overrides_default()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[MemoryManager]] - `uses` [INFERRED]
- [[MemoryProvider]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_5