---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L3492"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# All interrupt _vprint calls must use force=True so they are always visible.

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]
- [[TestInterruptVprintForceTrue]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2