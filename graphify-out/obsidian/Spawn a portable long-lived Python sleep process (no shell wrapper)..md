---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_zombie_process_cleanup.py"
type: "rationale"
community: "Community 1"
location: "L19"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# Spawn a portable long-lived Python sleep process (no shell wrapper).

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[_spawn_sleep()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_1