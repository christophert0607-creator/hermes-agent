---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_auxiliary_client.py"
type: "rationale"
community: "Community 6"
location: "L406"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# JWT with valid base64 but invalid JSON payload should pass through.

## Connections
- [[.test_jwt_invalid_json_payload_passes_through()]] - `rationale_for` [EXTRACTED]
- [[AnthropicAuxiliaryClient]] - `uses` [INFERRED]
- [[CodexAuxiliaryClient]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_6