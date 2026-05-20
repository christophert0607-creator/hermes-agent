---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_anthropic_error_handling.py"
type: "rationale"
community: "Community 0"
location: "L213"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# 529 should be retried with backoff. First call fails, second succeeds.

## Connections
- [[Platform]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_529_overloaded_is_retried_and_recovers()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0