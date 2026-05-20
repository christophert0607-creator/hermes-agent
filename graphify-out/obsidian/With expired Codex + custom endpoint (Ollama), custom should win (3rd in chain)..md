---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "rationale"
community: "Community 6"
location: "L339"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# With expired Codex + custom endpoint (Ollama), custom should win (3rd in chain).

## Connections
- [[.test_expired_codex_custom_endpoint_wins()]] - `rationale_for` [EXTRACTED]
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_6