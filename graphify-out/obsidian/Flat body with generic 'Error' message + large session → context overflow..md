---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L556"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Flat body with generic 'Error' message + large session → context overflow.

## Connections
- [[.test_400_flat_body_generic_large_session_still_context_overflow()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2