---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_session_reset_fix.py"
type: "rationale"
community: "Community 2"
location: "L113"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# reset_session_state() must not raise when context_compressor is None.

## Connections
- [[.test_reset_without_compressor_does_not_raise()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2