---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L342"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Generic 400 with small session → format error, not context overflow.

## Connections
- [[.test_400_generic_small_session_is_format_error()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2