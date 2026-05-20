---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session_env.py"
type: "rationale"
community: "Community 0"
location: "L14"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# _set_session_env should populate contextvars, not os.environ.

## Connections
- [[GatewayRunner]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[SessionContext]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_set_session_env_sets_contextvars()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0