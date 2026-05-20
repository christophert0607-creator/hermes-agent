---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L332"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Generic 400 with large session → context overflow heuristic.

## Connections
- [[.test_400_generic_large_session()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2