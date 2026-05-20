---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L497"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# quota' + 'resets at' with no status code → rate_limit.

## Connections
- [[.test_message_quota_with_reset_window_is_rate_limit()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2