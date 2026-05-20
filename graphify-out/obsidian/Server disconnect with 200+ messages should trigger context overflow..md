---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L788"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Server disconnect with 200+ messages should trigger context overflow.

## Connections
- [[.test_disconnect_large_by_message_count()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2