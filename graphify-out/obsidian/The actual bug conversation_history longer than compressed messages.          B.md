---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_compression_persistence.py"
type: "rationale"
community: "Community 1"
location: "L50"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# The actual bug: conversation_history longer than compressed messages.          B

## Connections
- [[.test_flush_after_compression_with_long_history()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1