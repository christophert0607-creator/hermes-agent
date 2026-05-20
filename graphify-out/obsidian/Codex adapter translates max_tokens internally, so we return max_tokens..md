---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "rationale"
community: "Community 6"
location: "L994"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# Codex adapter translates max_tokens internally, so we return max_tokens.

## Connections
- [[.test_codex_fallback_uses_max_tokens()]] - `rationale_for` [EXTRACTED]
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_6