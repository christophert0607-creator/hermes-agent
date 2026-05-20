---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_api_key_providers.py"
type: "rationale"
community: "Community 6"
location: "L300"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# ZAI_API_KEY should work when GLM_API_KEY is not set.

## Connections
- [[.test_fallback_env_var()]] - `rationale_for` [EXTRACTED]
- [[AuthError]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_6