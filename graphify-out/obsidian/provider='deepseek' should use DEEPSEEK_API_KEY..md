---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "rationale"
community: "Community 6"
location: "L489"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# provider='deepseek' should use DEEPSEEK_API_KEY.

## Connections
- [[.test_explicit_deepseek()]] - `rationale_for` [EXTRACTED]
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_6