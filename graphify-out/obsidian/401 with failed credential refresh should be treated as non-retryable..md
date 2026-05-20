---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_anthropic_error_handling.py"
type: "rationale"
community: "Community 0"
location: "L333"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# 401 with failed credential refresh should be treated as non-retryable.

## Connections
- [[Platform]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_401_refresh_fails_is_non_retryable()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0