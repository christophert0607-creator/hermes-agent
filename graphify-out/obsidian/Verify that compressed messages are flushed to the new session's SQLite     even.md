---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_compression_persistence.py"
type: "rationale"
community: "Community 1"
location: "L32"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# Verify that compressed messages are flushed to the new session's SQLite     even

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]
- [[TestFlushAfterCompression]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_1