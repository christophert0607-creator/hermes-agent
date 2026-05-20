---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_local_env_blocklist.py"
type: "rationale"
community: "Community 4"
location: "L114"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_4
---

# Tool and gateway secrets/config must not leak into subprocess env.

## Connections
- [[.test_tool_and_gateway_vars_are_stripped()]] - `rationale_for` [EXTRACTED]
- [[LocalEnvironment]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_4