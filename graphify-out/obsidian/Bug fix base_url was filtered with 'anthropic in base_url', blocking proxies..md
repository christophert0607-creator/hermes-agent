---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L3141"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Bug fix: base_url was filtered with 'anthropic in base_url', blocking proxies.

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]
- [[TestAnthropicBaseUrlPassthrough]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2