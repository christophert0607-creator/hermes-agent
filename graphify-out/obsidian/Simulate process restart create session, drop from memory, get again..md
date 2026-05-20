---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/acp/test_session.py"
type: "rationale"
community: "Community 15"
location: "L144"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_15
---

# Simulate process restart: create session, drop from memory, get again.

## Connections
- [[.test_get_session_restores_from_db()]] - `rationale_for` [EXTRACTED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionManager]] - `uses` [INFERRED]
- [[SessionState]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_15