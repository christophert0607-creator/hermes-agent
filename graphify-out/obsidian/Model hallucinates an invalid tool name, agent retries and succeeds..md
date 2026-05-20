---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L1669"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Model hallucinates an invalid tool name, agent retries and succeeds.

## Connections
- [[.test_invalid_tool_name_retry()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2