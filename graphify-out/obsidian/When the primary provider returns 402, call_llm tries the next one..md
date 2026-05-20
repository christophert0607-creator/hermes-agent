---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "rationale"
community: "Community 6"
location: "L1126"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# When the primary provider returns 402, call_llm tries the next one.

## Connections
- [[.test_402_triggers_fallback()]] - `rationale_for` [EXTRACTED]
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_6