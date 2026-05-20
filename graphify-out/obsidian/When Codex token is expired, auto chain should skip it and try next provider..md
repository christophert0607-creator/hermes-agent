---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "rationale"
community: "Community 6"
location: "L275"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# When Codex token is expired, auto chain should skip it and try next provider.

## Connections
- [[.test_expired_codex_falls_through_to_next()]] - `rationale_for` [EXTRACTED]
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_6