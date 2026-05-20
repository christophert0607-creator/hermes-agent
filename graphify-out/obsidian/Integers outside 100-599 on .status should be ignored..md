---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L110"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Integers outside 100-599 on .status should be ignored.

## Connections
- [[.test_rejects_non_http_status()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2