---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_memory_user_id.py"
type: "rationale"
community: "Community 5"
location: "L156"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_5
---

# Without user_id in kwargs, should use config default.

## Connections
- [[.test_no_user_id_falls_back_to_config()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[MemoryManager]] - `uses` [INFERRED]
- [[MemoryProvider]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_5