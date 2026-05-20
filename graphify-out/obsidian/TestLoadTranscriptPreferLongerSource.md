---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session.py"
type: "code"
community: "Community 0"
location: "L461"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_0
---

# TestLoadTranscriptPreferLongerSource

## Connections
- [[.test_both_empty_returns_empty()]] - `method` [EXTRACTED]
- [[.test_equal_length_prefers_sqlite()]] - `method` [EXTRACTED]
- [[.test_jsonl_longer_than_sqlite_returns_jsonl()]] - `method` [EXTRACTED]
- [[.test_sqlite_empty_falls_back_to_jsonl()]] - `method` [EXTRACTED]
- [[.test_sqlite_longer_than_jsonl_returns_sqlite()]] - `method` [EXTRACTED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[HomeChannel]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[Regression load_transcript must return whichever source (SQLite or JSONL)     h]] - `rationale_for` [EXTRACTED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]
- [[test_session.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_0