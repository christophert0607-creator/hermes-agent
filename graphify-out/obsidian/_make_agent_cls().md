---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_anthropic_error_handling.py"
type: "code"
community: "Community 0"
location: "L114"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_0
---

# _make_agent_cls()

## Connections
- [[Create an AIAgent subclass that raises error_cls on API calls.      If recover_a]] - `rationale_for` [EXTRACTED]
- [[test_400_bad_request_is_non_retryable()]] - `calls` [INFERRED]
- [[test_429_exhausts_all_retries_before_raising()]] - `calls` [INFERRED]
- [[test_429_rate_limit_is_retried_and_recovers()]] - `calls` [INFERRED]
- [[test_500_server_error_is_retried_and_recovers()]] - `calls` [INFERRED]
- [[test_529_overloaded_is_retried_and_recovers()]] - `calls` [INFERRED]
- [[test_anthropic_error_handling.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_0