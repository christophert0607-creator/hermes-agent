---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_compression_persistence.py"
type: "rationale"
community: "Community 1"
location: "L145"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# When agent.session_id differs from the original, history_offset must be 0.

## Connections
- [[.test_history_offset_zero_on_session_split()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1