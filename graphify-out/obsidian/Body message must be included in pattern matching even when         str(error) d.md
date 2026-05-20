---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L692"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Body message must be included in pattern matching even when         str(error) d

## Connections
- [[.test_body_message_enrichment()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2