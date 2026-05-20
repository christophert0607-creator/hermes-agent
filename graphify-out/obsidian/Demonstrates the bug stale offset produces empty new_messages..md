---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_compression_persistence.py"
type: "rationale"
community: "Community 1"
location: "L191"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# Demonstrates the bug: stale offset produces empty new_messages.

## Connections
- [[.test_new_messages_empty_with_stale_offset()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1