---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_agent_loop_tool_calling.py"
type: "rationale"
community: "Community 10"
location: "L342"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_10
---

# If the model calls a tool not in valid_tool_names, it gets an error.

## Connections
- [[AgentResult]] - `uses` [INFERRED]
- [[HermesAgentLoop]] - `uses` [INFERRED]
- [[test_unknown_tool_rejected()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_10