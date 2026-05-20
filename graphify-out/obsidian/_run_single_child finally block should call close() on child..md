---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_zombie_process_cleanup.py"
type: "rationale"
community: "Community 1"
location: "L251"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# _run_single_child finally block should call close() on child.

## Connections
- [[.test_run_single_child_calls_close()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1