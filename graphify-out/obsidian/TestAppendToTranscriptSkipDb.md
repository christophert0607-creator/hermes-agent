---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_860_dedup.py"
type: "code"
community: "Community 1"
location: "L170"
tags:
  - graphify/code
  - graphify/EXTRACTED
  - community/Community_1
---

# TestAppendToTranscriptSkipDb

## Connections
- [[.test_default_writes_both()]] - `method` [EXTRACTED]
- [[.test_skip_db_prevents_sqlite_write()]] - `method` [EXTRACTED]
- [[.test_skip_db_writes_jsonl_only()]] - `method` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]
- [[Verify skip_db=True writes JSONL but not SQLite.]] - `rationale_for` [EXTRACTED]
- [[test_860_dedup.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/EXTRACTED #community/Community_1