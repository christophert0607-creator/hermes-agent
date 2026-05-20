---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_tool.py"
type: "rationale"
community: "Community 7"
location: "L1203"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_7
---

# Return a patch for _run_on_mcp_loop that runs the coroutine directly.

## Connections
- [[._patch_mcp_loop()_1]] - `rationale_for` [EXTRACTED]
- [[MCPServerTask]] - `uses` [INFERRED]
- [[SamplingHandler]] - `uses` [INFERRED]
- [[ToolRegistry]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_7