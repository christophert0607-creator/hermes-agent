---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L489"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# usage limit' with no transient signal and no status code → billing.

## Connections
- [[.test_message_usage_limit_no_retry_signal_is_billing()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2