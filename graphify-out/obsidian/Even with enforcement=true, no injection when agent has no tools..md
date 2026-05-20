---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L801"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Even with enforcement=true, no injection when agent has no tools.

## Connections
- [[.test_no_tools_never_injects()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2