---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L504"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# limit exceeded' + 'wait' with no status code → rate_limit.

## Connections
- [[.test_message_limit_exceeded_with_wait_is_rate_limit()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2