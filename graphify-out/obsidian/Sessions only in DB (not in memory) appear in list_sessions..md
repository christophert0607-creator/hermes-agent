---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/acp/test_session.py"
type: "rationale"
community: "Community 15"
location: "L195"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_15
---

# Sessions only in DB (not in memory) appear in list_sessions.

## Connections
- [[.test_list_sessions_includes_db_only()]] - `rationale_for` [EXTRACTED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionManager]] - `uses` [INFERRED]
- [[SessionState]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_15