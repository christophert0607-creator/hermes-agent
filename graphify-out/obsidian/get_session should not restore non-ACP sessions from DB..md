---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/acp/test_session.py"
type: "rationale"
community: "Community 15"
location: "L241"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_15
---

# get_session should not restore non-ACP sessions from DB.

## Connections
- [[.test_only_restores_acp_sessions()]] - `rationale_for` [EXTRACTED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionManager]] - `uses` [INFERRED]
- [[SessionState]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_15