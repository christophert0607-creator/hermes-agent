---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L521"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# 400 with descriptive message (not context overflow) → format error.

## Connections
- [[.test_400_descriptive_format_error()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2