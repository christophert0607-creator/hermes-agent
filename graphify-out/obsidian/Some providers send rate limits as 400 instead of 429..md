---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L650"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Some providers send rate limits as 400 instead of 429.

## Connections
- [[.test_400_with_rate_limit_text()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2