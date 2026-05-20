---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_tool.py"
type: "rationale"
community: "Community 7"
location: "L765"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_7
---

# Only safe baseline vars and XDG_* from os.environ are included.

## Connections
- [[.test_only_safe_vars_passed()]] - `rationale_for` [EXTRACTED]
- [[MCPServerTask]] - `uses` [INFERRED]
- [[SamplingHandler]] - `uses` [INFERRED]
- [[ToolRegistry]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_7