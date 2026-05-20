---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_ctx_halving_fix.py"
type: "rationale"
community: "Community 2"
location: "L130"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# When context_length is 8K (local model), output cap is clamped to 7999.

## Connections
- [[.test_clamping_fires_for_tiny_custom_window()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2