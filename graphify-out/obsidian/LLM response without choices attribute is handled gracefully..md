---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_tool.py"
type: "rationale"
community: "Community 7"
location: "L2165"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_7
---

# LLM response without choices attribute is handled gracefully.

## Connections
- [[.test_missing_choices_attr_returns_error()]] - `rationale_for` [EXTRACTED]
- [[MCPServerTask]] - `uses` [INFERRED]
- [[SamplingHandler]] - `uses` [INFERRED]
- [[ToolRegistry]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_7