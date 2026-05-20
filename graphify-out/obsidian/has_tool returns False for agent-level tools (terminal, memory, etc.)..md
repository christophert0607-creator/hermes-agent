---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_memory_provider.py"
type: "rationale"
community: "Community 5"
location: "L432"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_5
---

# has_tool returns False for agent-level tools (terminal, memory, etc.).

## Connections
- [[.test_has_tool_returns_false_for_builtin_tools()]] - `rationale_for` [EXTRACTED]
- [[MemoryManager]] - `uses` [INFERRED]
- [[MemoryProvider]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_5