---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_zombie_process_cleanup.py"
type: "rationale"
community: "Community 1"
location: "L191"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# gateway stop() should call close() on all running agents.

## Connections
- [[.test_gateway_stop_calls_close()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1