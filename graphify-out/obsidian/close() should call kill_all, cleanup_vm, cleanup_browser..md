---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_zombie_process_cleanup.py"
type: "rationale"
community: "Community 1"
location: "L101"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# close() should call kill_all, cleanup_vm, cleanup_browser.

## Connections
- [[.test_close_calls_cleanup_functions()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1