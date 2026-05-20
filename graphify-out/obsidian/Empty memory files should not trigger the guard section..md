---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_flush_memory_stale_guard.py"
type: "rationale"
community: "Community 2"
location: "L132"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Empty memory files should not trigger the guard section.

## Connections
- [[.test_empty_memory_files_no_injection()]] - `rationale_for` [EXTRACTED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[KawaiiSpinner]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2