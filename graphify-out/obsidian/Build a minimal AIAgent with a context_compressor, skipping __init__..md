---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_switch_model_context.py"
type: "rationale"
community: "Community 2"
location: "L10"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Build a minimal AIAgent with a context_compressor, skipping __init__.

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]
- [[_make_agent_with_compressor()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2