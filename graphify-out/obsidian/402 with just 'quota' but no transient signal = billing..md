---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L179"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# 402 with just 'quota' but no transient signal = billing.

## Connections
- [[.test_quota_without_retry()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2