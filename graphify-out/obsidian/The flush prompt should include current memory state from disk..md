---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_flush_memory_stale_guard.py"
type: "rationale"
community: "Community 2"
location: "L84"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# The flush prompt should include current memory state from disk.

## Connections
- [[GatewayRunner]] - `uses` [INFERRED]
- [[KawaiiSpinner]] - `uses` [INFERRED]
- [[TestMemoryInjection]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2