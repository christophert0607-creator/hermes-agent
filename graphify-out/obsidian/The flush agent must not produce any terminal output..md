---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_flush_memory_stale_guard.py"
type: "rationale"
community: "Community 2"
location: "L153"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# The flush agent must not produce any terminal output.

## Connections
- [[GatewayRunner]] - `uses` [INFERRED]
- [[KawaiiSpinner]] - `uses` [INFERRED]
- [[TestFlushAgentSilenced]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2