---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_memory_user_id.py"
type: "rationale"
community: "Community 5"
location: "L284"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_5
---

# AIAgent should have None user_id when not provided (CLI mode).

## Connections
- [[.test_user_id_none_by_default()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[MemoryManager]] - `uses` [INFERRED]
- [[MemoryProvider]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_5