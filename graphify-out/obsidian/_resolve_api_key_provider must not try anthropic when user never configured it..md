---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "rationale"
community: "Community 6"
location: "L1198"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# _resolve_api_key_provider must not try anthropic when user never configured it.

## Connections
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]
- [[test_resolve_api_key_provider_skips_unconfigured_anthropic()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_6