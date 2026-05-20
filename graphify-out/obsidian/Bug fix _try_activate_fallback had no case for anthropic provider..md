---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L2985"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Bug fix: _try_activate_fallback had no case for anthropic provider.

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]
- [[TestFallbackAnthropicProvider]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2