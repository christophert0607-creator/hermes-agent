---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "rationale"
community: "Community 6"
location: "L921"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# AUXILIARY_VISION_PROVIDER should not affect text tasks.

## Connections
- [[.test_text_with_vision_provider_override()]] - `rationale_for` [EXTRACTED]
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_6