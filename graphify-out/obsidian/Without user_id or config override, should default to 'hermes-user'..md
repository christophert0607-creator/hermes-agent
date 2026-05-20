---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_memory_user_id.py"
type: "rationale"
community: "Community 5"
location: "L171"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_5
---

# Without user_id or config override, should default to 'hermes-user'.

## Connections
- [[.test_no_user_id_no_config_uses_hermes_user()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[MemoryManager]] - `uses` [INFERRED]
- [[MemoryProvider]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_5