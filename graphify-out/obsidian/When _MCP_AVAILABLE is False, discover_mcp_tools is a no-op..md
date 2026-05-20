---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_tool.py"
type: "rationale"
community: "Community 7"
location: "L657"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_7
---

# When _MCP_AVAILABLE is False, discover_mcp_tools is a no-op.

## Connections
- [[.test_mcp_unavailable_returns_empty()]] - `rationale_for` [EXTRACTED]
- [[MCPServerTask]] - `uses` [INFERRED]
- [[SamplingHandler]] - `uses` [INFERRED]
- [[ToolRegistry]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_7