---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "rationale"
community: "Community 6"
location: "L199"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# Test that OAuth tokens get is_oauth=True in auxiliary Anthropic client.

## Connections
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]
- [[TestAnthropicOAuthFlag]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_6