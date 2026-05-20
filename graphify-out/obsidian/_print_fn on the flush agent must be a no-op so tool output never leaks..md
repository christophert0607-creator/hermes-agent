---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_flush_memory_stale_guard.py"
type: "rationale"
community: "Community 2"
location: "L156"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# _print_fn on the flush agent must be a no-op so tool output never leaks.

## Connections
- [[.test_print_fn_set_to_noop()]] - `rationale_for` [EXTRACTED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[KawaiiSpinner]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2