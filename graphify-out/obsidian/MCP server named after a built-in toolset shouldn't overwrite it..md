---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_tool.py"
type: "rationale"
community: "Community 7"
location: "L526"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_7
---

# MCP server named after a built-in toolset shouldn't overwrite it.

## Connections
- [[.test_server_toolset_skips_builtin_collision()]] - `rationale_for` [EXTRACTED]
- [[MCPServerTask]] - `uses` [INFERRED]
- [[SamplingHandler]] - `uses` [INFERRED]
- [[ToolRegistry]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_7