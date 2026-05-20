---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L660"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Some providers send billing errors as 400.

## Connections
- [[.test_400_with_billing_text()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2