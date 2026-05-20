---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_ctx_halving_fix.py"
type: "rationale"
community: "Community 2"
location: "L201"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# A second _build_api_kwargs call uses the normal max_tokens path.

## Connections
- [[.test_subsequent_call_uses_self_max_tokens()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2