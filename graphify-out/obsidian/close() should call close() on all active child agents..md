---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_zombie_process_cleanup.py"
type: "rationale"
community: "Community 1"
location: "L140"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# close() should call close() on all active child agents.

## Connections
- [[.test_close_propagates_to_children()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1