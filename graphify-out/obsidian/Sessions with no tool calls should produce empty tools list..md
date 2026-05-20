---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_insights.py"
type: "rationale"
community: "Community 1"
location: "L635"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# Sessions with no tool calls should produce empty tools list.

## Connections
- [[.test_no_tool_calls()]] - `rationale_for` [EXTRACTED]
- [[InsightsEngine]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1