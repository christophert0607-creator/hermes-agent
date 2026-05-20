---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "rationale"
community: "Community 6"
location: "L1154"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# Non-payment errors (500, connection, etc.) should NOT trigger fallback.

## Connections
- [[.test_non_payment_error_not_caught()]] - `rationale_for` [EXTRACTED]
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_6