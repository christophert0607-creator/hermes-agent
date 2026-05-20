---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_860_dedup.py"
type: "rationale"
community: "Community 1"
location: "L200"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# With skip_db=True and a real DB, message does NOT appear in SQLite.

## Connections
- [[.test_skip_db_prevents_sqlite_write()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1