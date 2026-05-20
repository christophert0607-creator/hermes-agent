---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L670"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# 200 status with error in body — should be unknown, not crash.

## Connections
- [[.test_200_with_error_body()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2