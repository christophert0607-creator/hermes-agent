---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "rationale"
community: "Community 6"
location: "L966"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# A task with no provider env var falls through to auto chain.

## Connections
- [[.test_task_without_override_uses_auto()]] - `rationale_for` [EXTRACTED]
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_6