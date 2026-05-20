---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "code"
community: "Community 6"
location: "L1015"
tags:
  - graphify/code
  - graphify/EXTRACTED
  - community/Community_6
---

# TestIsPaymentError

## Connections
- [[.test_402_status_code()]] - `method` [EXTRACTED]
- [[.test_402_with_credits_message()]] - `method` [EXTRACTED]
- [[.test_429_with_credits_message()]] - `method` [EXTRACTED]
- [[.test_429_without_credits_message_is_not_payment()]] - `method` [EXTRACTED]
- [[.test_generic_500_is_not_payment()]] - `method` [EXTRACTED]
- [[.test_no_status_code_no_message()]] - `method` [EXTRACTED]
- [[.test_no_status_code_with_billing_message()]] - `method` [EXTRACTED]
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]
- [[_is_payment_error detects 402 and credit-related errors.]] - `rationale_for` [EXTRACTED]
- [[test_auxiliary_client.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/EXTRACTED #community/Community_6