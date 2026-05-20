---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L1827"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# After 3 empty retries, fallback provider is activated and produces content.

## Connections
- [[.test_empty_response_triggers_fallback_provider()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2