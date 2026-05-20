---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_ctx_halving_fix.py"
type: "rationale"
community: "Community 2"
location: "L185"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# When _ephemeral_max_output_tokens is set, it overrides self.max_tokens.

## Connections
- [[.test_ephemeral_override_is_used_on_first_call()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2