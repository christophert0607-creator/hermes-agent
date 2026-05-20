---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_860_dedup.py"
type: "rationale"
community: "Community 1"
location: "L171"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# Verify skip_db=True writes JSONL but not SQLite.

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]
- [[TestAppendToTranscriptSkipDb]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_1