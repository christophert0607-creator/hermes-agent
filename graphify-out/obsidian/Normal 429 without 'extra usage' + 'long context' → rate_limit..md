---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L396"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Normal 429 without 'extra usage' + 'long context' → rate_limit.

## Connections
- [[.test_normal_429_not_long_context()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2