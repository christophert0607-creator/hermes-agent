---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_ctx_halving_fix.py"
type: "rationale"
community: "Community 2"
location: "L212"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Without an ephemeral override, self.max_tokens is used normally.

## Connections
- [[.test_no_ephemeral_uses_self_max_tokens_directly()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2