---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_compression_persistence.py"
type: "rationale"
community: "Community 1"
location: "L174"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# After compression with offset=0, new_messages should be ALL agent messages.

## Connections
- [[.test_new_messages_extraction_after_split()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1