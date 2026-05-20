---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_tool.py"
type: "rationale"
community: "Community 7"
location: "L2800"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_7
---

# An MCP tool whose prefixed name collides with a built-in is skipped.

## Connections
- [[.test_mcp_tool_skipped_when_builtin_exists()]] - `rationale_for` [EXTRACTED]
- [[MCPServerTask]] - `uses` [INFERRED]
- [[SamplingHandler]] - `uses` [INFERRED]
- [[ToolRegistry]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_7