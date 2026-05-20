---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_ctx_halving_fix.py"
type: "rationale"
community: "Community 2"
location: "L46"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Canonical Anthropic error: max_tokens: X > context_window: Y - input_tokens: Z =

## Connections
- [[.test_anthropic_canonical_format()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2