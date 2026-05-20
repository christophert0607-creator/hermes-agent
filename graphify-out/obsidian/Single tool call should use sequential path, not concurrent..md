---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L1184"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Single tool call should use sequential path, not concurrent.

## Connections
- [[.test_single_tool_uses_sequential_path()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2