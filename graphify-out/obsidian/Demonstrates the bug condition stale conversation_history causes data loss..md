---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_compression_persistence.py"
type: "rationale"
community: "Community 1"
location: "L103"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# Demonstrates the bug condition: stale conversation_history causes data loss.

## Connections
- [[.test_flush_with_stale_history_loses_messages()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1