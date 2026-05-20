---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_ctx_halving_fix.py"
type: "rationale"
community: "Community 2"
location: "L140"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Explicit max_tokens larger than a small window is clamped.

## Connections
- [[.test_explicit_max_tokens_clamped_when_exceeds_window()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2