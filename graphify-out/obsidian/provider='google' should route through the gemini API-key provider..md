---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "rationale"
community: "Community 6"
location: "L505"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# provider='google' should route through the gemini API-key provider.

## Connections
- [[.test_explicit_google_alias_uses_gemini_credentials()]] - `rationale_for` [EXTRACTED]
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_6