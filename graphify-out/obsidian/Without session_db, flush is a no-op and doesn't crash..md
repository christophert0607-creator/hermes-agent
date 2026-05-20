---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_860_dedup.py"
type: "rationale"
community: "Community 1"
location: "L282"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# Without session_db, flush is a no-op and doesn't crash.

## Connections
- [[.test_no_session_db_noop()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1