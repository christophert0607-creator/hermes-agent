---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_tool.py"
type: "rationale"
community: "Community 7"
location: "L2797"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_7
---

# MCP tools that collide with built-in tool names are skipped.

## Connections
- [[MCPServerTask]] - `uses` [INFERRED]
- [[SamplingHandler]] - `uses` [INFERRED]
- [[TestMCPBuiltinCollisionGuard]] - `rationale_for` [EXTRACTED]
- [[ToolRegistry]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_7