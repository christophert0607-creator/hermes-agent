---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_ctx_halving_fix.py"
type: "rationale"
community: "Community 2"
location: "L125"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Opus 4.6 native output (128K) < context window (200K) — no clamping.

## Connections
- [[.test_no_clamping_when_output_ceiling_fits_in_window()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2