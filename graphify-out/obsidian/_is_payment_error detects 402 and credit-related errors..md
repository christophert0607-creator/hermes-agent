---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "rationale"
community: "Community 6"
location: "L1016"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# _is_payment_error detects 402 and credit-related errors.

## Connections
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]
- [[TestIsPaymentError]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_6