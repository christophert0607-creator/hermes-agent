---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "rationale"
community: "Community 2"
location: "L253"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Alibaba/DashScope returns a unique throttling message.          Port from anomal

## Connections
- [[.test_alibaba_rate_increased_too_quickly()]] - `rationale_for` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2