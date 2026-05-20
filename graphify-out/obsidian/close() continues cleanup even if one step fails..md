---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_zombie_process_cleanup.py"
type: "rationale"
community: "Community 1"
location: "L161"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# close() continues cleanup even if one step fails.

## Connections
- [[.test_close_survives_partial_failures()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1