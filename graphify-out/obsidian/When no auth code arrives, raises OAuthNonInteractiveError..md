---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_oauth.py"
type: "rationale"
community: "Community 24"
location: "L370"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_24
---

# When no auth code arrives, raises OAuthNonInteractiveError.

## Connections
- [[.test_raises_on_timeout_instead_of_input()]] - `rationale_for` [EXTRACTED]
- [[HermesTokenStorage]] - `uses` [INFERRED]
- [[OAuthNonInteractiveError]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_24