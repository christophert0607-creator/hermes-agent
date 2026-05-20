---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L162"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# 402 with 'usage limit' + 'try again' = rate limit, not billing.

## Connections
- [[.test_transient_usage_limit()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2