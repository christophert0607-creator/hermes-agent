---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_zombie_process_cleanup.py"
type: "rationale"
community: "Community 1"
location: "L228"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# _evict_cached_agent() should NOT call close() — it's also used         for non-d

## Connections
- [[.test_evict_does_not_call_close()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1