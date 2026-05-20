---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_ctx_halving_fix.py"
type: "rationale"
community: "Community 2"
location: "L145"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Without context_length the native output ceiling is used directly.

## Connections
- [[.test_no_context_length_uses_native_ceiling()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2