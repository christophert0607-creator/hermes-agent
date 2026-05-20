---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L3874"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Unreachable retry_count >= max_retries after raise must not exist.

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]
- [[TestDeadRetryCode]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2