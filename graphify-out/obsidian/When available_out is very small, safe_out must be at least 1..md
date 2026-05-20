---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_ctx_halving_fix.py"
type: "rationale"
community: "Community 2"
location: "L310"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# When available_out is very small, safe_out must be at least 1.

## Connections
- [[.test_safety_margin_never_goes_below_one()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2