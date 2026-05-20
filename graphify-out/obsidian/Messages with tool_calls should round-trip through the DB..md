---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/acp/test_session.py"
type: "rationale"
community: "Community 15"
location: "L262"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_15
---

# Messages with tool_calls should round-trip through the DB.

## Connections
- [[.test_tool_calls_persisted()]] - `rationale_for` [EXTRACTED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionManager]] - `uses` [INFERRED]
- [[SessionState]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_15