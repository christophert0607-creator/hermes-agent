---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L2194"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Exhausted retries on invalid (empty choices) response must not IndexError.

## Connections
- [[.test_invalid_response_returns_error_not_crash()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2