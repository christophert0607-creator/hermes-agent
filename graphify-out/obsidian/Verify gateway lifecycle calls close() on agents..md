---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_zombie_process_cleanup.py"
type: "rationale"
community: "Community 1"
location: "L188"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# Verify gateway lifecycle calls close() on agents.

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[TestGatewayCleanupWiring]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_1