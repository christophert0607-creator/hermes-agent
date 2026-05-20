---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_flush_memory_stale_guard.py"
type: "rationale"
community: "Community 2"
location: "L72"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Return (runner, tmp_agent, fake_run_agent) with run_agent mocked in sys.modules.

## Connections
- [[GatewayRunner]] - `uses` [INFERRED]
- [[KawaiiSpinner]] - `uses` [INFERRED]
- [[_make_flush_context()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2