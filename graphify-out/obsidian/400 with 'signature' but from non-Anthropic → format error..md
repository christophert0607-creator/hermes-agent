---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L378"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# 400 with 'signature' but from non-Anthropic → format error.

## Connections
- [[.test_non_anthropic_400_with_signature_not_classified_as_thinking()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2