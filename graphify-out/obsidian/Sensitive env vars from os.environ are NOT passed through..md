---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_tool.py"
type: "rationale"
community: "Community 7"
location: "L825"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_7
---

# Sensitive env vars from os.environ are NOT passed through.

## Connections
- [[.test_secret_vars_excluded()]] - `rationale_for` [EXTRACTED]
- [[MCPServerTask]] - `uses` [INFERRED]
- [[SamplingHandler]] - `uses` [INFERRED]
- [[ToolRegistry]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_7