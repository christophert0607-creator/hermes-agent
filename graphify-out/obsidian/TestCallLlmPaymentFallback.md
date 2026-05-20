---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "code"
community: "Community 6"
location: "L1117"
tags:
  - graphify/code
  - graphify/EXTRACTED
  - community/Community_6
---

# TestCallLlmPaymentFallback

## Connections
- [[._make_402_error()]] - `method` [EXTRACTED]
- [[.test_402_triggers_fallback()]] - `method` [EXTRACTED]
- [[.test_402_with_no_fallback_reraises()]] - `method` [EXTRACTED]
- [[.test_non_payment_error_not_caught()]] - `method` [EXTRACTED]
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]
- [[call_llm() retries with a different provider on 402  payment errors.]] - `rationale_for` [EXTRACTED]
- [[test_auxiliary_client.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/EXTRACTED #community/Community_6