---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_anthropic_error_handling.py"
type: "rationale"
community: "Community 0"
location: "L78"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Simulates Anthropic 400 bad request error (non-retryable).

## Connections
- [[Platform]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[_BadRequestError]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0