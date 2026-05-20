---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L633"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Must not infinite-loop on circular __cause__.

## Connections
- [[.test_circular_cause_chain()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2