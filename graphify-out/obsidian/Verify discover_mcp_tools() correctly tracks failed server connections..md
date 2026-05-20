---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_tool.py"
type: "rationale"
community: "Community 7"
location: "L2408"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_7
---

# Verify discover_mcp_tools() correctly tracks failed server connections.

## Connections
- [[MCPServerTask]] - `uses` [INFERRED]
- [[SamplingHandler]] - `uses` [INFERRED]
- [[TestDiscoveryFailedCount]] - `rationale_for` [EXTRACTED]
- [[ToolRegistry]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_7