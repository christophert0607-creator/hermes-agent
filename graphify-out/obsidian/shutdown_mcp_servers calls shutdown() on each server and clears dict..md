---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_tool.py"
type: "rationale"
community: "Community 7"
location: "L686"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_7
---

# shutdown_mcp_servers calls shutdown() on each server and clears dict.

## Connections
- [[.test_shutdown_clears_servers()]] - `rationale_for` [EXTRACTED]
- [[MCPServerTask]] - `uses` [INFERRED]
- [[SamplingHandler]] - `uses` [INFERRED]
- [[ToolRegistry]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_7