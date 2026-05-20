---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_tool.py"
type: "rationale"
community: "Community 7"
location: "L2145"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_7
---

# LLM returning choices=None is handled gracefully, not TypeError.

## Connections
- [[.test_none_choices_returns_error()]] - `rationale_for` [EXTRACTED]
- [[MCPServerTask]] - `uses` [INFERRED]
- [[SamplingHandler]] - `uses` [INFERRED]
- [[ToolRegistry]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_7