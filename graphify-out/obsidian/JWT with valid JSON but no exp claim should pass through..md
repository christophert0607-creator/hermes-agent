---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "rationale"
community: "Community 6"
location: "L384"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# JWT with valid JSON but no exp claim should pass through.

## Connections
- [[.test_jwt_missing_exp_passes_through()]] - `rationale_for` [EXTRACTED]
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_6