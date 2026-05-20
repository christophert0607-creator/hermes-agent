---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L218"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# OpenRouter 403 'key limit exceeded' is billing, not auth.

## Connections
- [[.test_403_key_limit_classified_as_billing()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2