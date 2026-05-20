---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L775"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Many small messages (>80) should trigger context overflow heuristic.

## Connections
- [[.test_generic_400_large_by_message_count()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2