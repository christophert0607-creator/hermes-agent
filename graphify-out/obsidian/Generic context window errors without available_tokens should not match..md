---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_ctx_halving_fix.py"
type: "rationale"
community: "Community 2"
location: "L83"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Generic context window errors without available_tokens should not match.

## Connections
- [[.test_generic_context_window_exceeded()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2