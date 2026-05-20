---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_ctx_halving_fix.py"
type: "rationale"
community: "Community 2"
location: "L284"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Genuine prompt-too-long errors must still use get_next_probe_tier.

## Connections
- [[.test_prompt_too_long_still_triggers_probe_tier()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2