---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_api_key_providers.py"
type: "rationale"
community: "Community 6"
location: "L858"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_6
---

# Ensure the auto-detect logic doesn't leak to other providers.

## Connections
- [[.test_non_kimi_providers_unaffected()]] - `rationale_for` [EXTRACTED]
- [[AuthError]] - `uses` [INFERRED]
- [[ProviderConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_6