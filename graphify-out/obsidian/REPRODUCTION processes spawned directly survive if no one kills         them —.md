---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_zombie_process_cleanup.py"
type: "rationale"
community: "Community 1"
location: "L38"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# REPRODUCTION: processes spawned directly survive if no one kills         them —

## Connections
- [[.test_orphaned_processes_survive_without_cleanup()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1