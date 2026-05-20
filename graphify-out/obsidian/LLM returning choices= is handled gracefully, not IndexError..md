---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_tool.py"
type: "rationale"
community: "Community 7"
location: "L2125"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_7
---

# LLM returning choices=[] is handled gracefully, not IndexError.

## Connections
- [[.test_empty_choices_returns_error()]] - `rationale_for` [EXTRACTED]
- [[MCPServerTask]] - `uses` [INFERRED]
- [[SamplingHandler]] - `uses` [INFERRED]
- [[ToolRegistry]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_7