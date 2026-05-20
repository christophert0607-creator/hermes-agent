---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_agent_loop_tool_calling.py"
type: "rationale"
community: "Community 10"
location: "L208"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_10
---

# Model should call a single tool, get the result, and respond.

## Connections
- [[AgentResult]] - `uses` [INFERRED]
- [[HermesAgentLoop]] - `uses` [INFERRED]
- [[test_single_tool_call()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_10