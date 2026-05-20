---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_session_reset_fix.py"
type: "rationale"
community: "Community 2"
location: "L58"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# reset_session_state() must clear ALL session-scoped state.

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]
- [[TestResetSessionState]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2