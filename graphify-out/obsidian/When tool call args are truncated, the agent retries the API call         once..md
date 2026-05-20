---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L2124"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# When tool call args are truncated, the agent retries the API call         once.

## Connections
- [[.test_truncated_tool_call_retries_once_before_refusing()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2