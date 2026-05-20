---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_memory_user_id.py"
type: "rationale"
community: "Community 5"
location: "L185"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_5
---

# Two providers initialized with different user_ids should be scoped differently.

## Connections
- [[.test_different_users_get_different_ids()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[MemoryManager]] - `uses` [INFERRED]
- [[MemoryProvider]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_5