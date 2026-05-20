---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "rationale"
community: "Community 6"
location: "L1071"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# _try_payment_fallback skips the failed provider and tries alternatives.

## Connections
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]
- [[TestTryPaymentFallback]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_6