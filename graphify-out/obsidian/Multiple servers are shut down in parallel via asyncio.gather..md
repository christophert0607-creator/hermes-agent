---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_tool.py"
type: "rationale"
community: "Community 7"
location: "L727"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_7
---

# Multiple servers are shut down in parallel via asyncio.gather.

## Connections
- [[.test_shutdown_is_parallel()]] - `rationale_for` [EXTRACTED]
- [[MCPServerTask]] - `uses` [INFERRED]
- [[SamplingHandler]] - `uses` [INFERRED]
- [[ToolRegistry]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_7