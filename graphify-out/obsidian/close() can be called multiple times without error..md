---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_zombie_process_cleanup.py"
type: "rationale"
community: "Community 1"
location: "L124"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# close() can be called multiple times without error.

## Connections
- [[.test_close_is_idempotent()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1