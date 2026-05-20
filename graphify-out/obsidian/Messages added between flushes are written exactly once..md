---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_860_dedup.py"
type: "rationale"
community: "Community 1"
location: "L72"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# Messages added between flushes are written exactly once.

## Connections
- [[.test_flush_writes_incrementally()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1