---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_tool.py"
type: "rationale"
community: "Community 7"
location: "L2233"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_7
---

# Malformed JSON arguments get wrapped in {"_raw": ...}.

## Connections
- [[.test_invalid_json_wrapped_as_raw()]] - `rationale_for` [EXTRACTED]
- [[MCPServerTask]] - `uses` [INFERRED]
- [[SamplingHandler]] - `uses` [INFERRED]
- [[ToolRegistry]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_7