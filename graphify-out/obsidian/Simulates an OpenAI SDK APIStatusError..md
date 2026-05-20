---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L18"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Simulates an OpenAI SDK APIStatusError.

## Connections
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]
- [[MockAPIError]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2