---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L2164"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Regression: retry_count > max_retries was dead code (off-by-one).      When retr

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]
- [[TestRetryExhaustion]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2