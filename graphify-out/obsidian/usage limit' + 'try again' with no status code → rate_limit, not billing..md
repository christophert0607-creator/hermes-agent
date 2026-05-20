---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L480"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# usage limit' + 'try again' with no status code → rate_limit, not billing.

## Connections
- [[.test_message_usage_limit_transient_is_rate_limit()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2