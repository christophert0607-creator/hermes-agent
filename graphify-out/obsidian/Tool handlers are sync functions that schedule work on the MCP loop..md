---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_tool.py"
type: "rationale"
community: "Community 7"
location: "L180"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_7
---

# Tool handlers are sync functions that schedule work on the MCP loop.

## Connections
- [[MCPServerTask]] - `uses` [INFERRED]
- [[SamplingHandler]] - `uses` [INFERRED]
- [[TestToolHandler]] - `rationale_for` [EXTRACTED]
- [[ToolRegistry]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_7