---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_anthropic_error_handling.py"
type: "rationale"
community: "Community 0"
location: "L234"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# 400 should fail immediately with only 1 API call (regression guard).

## Connections
- [[Platform]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_400_bad_request_is_non_retryable()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0