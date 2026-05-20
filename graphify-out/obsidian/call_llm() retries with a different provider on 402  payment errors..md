---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "rationale"
community: "Community 6"
location: "L1118"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# call_llm() retries with a different provider on 402 / payment errors.

## Connections
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]
- [[TestCallLlmPaymentFallback]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_6