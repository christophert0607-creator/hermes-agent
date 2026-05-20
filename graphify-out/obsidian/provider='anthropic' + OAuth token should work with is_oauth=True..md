---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "rationale"
community: "Community 6"
location: "L443"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# provider='anthropic' + OAuth token should work with is_oauth=True.

## Connections
- [[.test_explicit_anthropic_oauth()]] - `rationale_for` [EXTRACTED]
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_6