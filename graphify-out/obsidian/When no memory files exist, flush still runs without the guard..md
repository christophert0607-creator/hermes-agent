---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_flush_memory_stale_guard.py"
type: "rationale"
community: "Community 2"
location: "L113"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# When no memory files exist, flush still runs without the guard.

## Connections
- [[.test_flush_works_without_memory_files()]] - `rationale_for` [EXTRACTED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[KawaiiSpinner]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2