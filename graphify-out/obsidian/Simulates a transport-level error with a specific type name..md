---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L26"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Simulates a transport-level error with a specific type name.

## Connections
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]
- [[MockTransportError]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2