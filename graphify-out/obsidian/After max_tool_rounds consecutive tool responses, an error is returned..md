---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_tool.py"
type: "rationale"
community: "Community 7"
location: "L2011"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_7
---

# After max_tool_rounds consecutive tool responses, an error is returned.

## Connections
- [[.test_max_tool_rounds_enforcement()]] - `rationale_for` [EXTRACTED]
- [[MCPServerTask]] - `uses` [INFERRED]
- [[SamplingHandler]] - `uses` [INFERRED]
- [[ToolRegistry]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_7