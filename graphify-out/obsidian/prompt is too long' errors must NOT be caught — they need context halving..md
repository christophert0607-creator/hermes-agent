---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_ctx_halving_fix.py"
type: "rationale"
community: "Community 2"
location: "L78"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# prompt is too long' errors must NOT be caught — they need context halving.

## Connections
- [[.test_prompt_too_long_is_not_output_cap_error()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2