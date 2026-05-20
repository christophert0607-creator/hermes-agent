---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_minimax_provider.py"
type: "rationale"
community: "Community 1"
location: "L331"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_1
---

# switch_model() should NOT call resolve_anthropic_token() for MiniMax.

## Connections
- [[.test_switch_to_minimax_does_not_resolve_anthropic_token()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_1