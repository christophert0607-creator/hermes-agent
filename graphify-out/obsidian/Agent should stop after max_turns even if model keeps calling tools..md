---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_agent_loop_tool_calling.py"
type: "rationale"
community: "Community 10"
location: "L375"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_10
---

# Agent should stop after max_turns even if model keeps calling tools.

## Connections
- [[AgentResult]] - `uses` [INFERRED]
- [[HermesAgentLoop]] - `uses` [INFERRED]
- [[test_max_turns_limit()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_10