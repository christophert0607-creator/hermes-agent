---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L2218"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Exhausted retries on API errors must return error result, not crash.

## Connections
- [[.test_api_error_returns_gracefully_after_retries()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2