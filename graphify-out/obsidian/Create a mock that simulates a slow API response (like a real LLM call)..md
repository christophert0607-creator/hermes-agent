---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_real_interrupt_subagent.py"
type: "rationale"
community: "Community 2"
location: "L18"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Create a mock that simulates a slow API response (like a real LLM call).

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[IterationBudget]] - `uses` [INFERRED]
- [[_make_slow_api_response()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2