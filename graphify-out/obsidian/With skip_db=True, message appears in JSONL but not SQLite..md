---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_860_dedup.py"
type: "rationale"
community: "Community 1"
location: "L185"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# With skip_db=True, message appears in JSONL but not SQLite.

## Connections
- [[.test_skip_db_writes_jsonl_only()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1