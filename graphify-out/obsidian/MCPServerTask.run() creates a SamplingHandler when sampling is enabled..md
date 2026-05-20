---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_tool.py"
type: "rationale"
community: "Community 7"
location: "L2351"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_7
---

# MCPServerTask.run() creates a SamplingHandler when sampling is enabled.

## Connections
- [[.test_sampling_handler_created_when_enabled()]] - `rationale_for` [EXTRACTED]
- [[MCPServerTask]] - `uses` [INFERRED]
- [[SamplingHandler]] - `uses` [INFERRED]
- [[ToolRegistry]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_7