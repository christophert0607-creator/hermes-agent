---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_oauth.py"
type: "rationale"
community: "Community 24"
location: "L252"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_24
---

# Verify concurrent OAuth flows don't share state.

## Connections
- [[HermesTokenStorage]] - `uses` [INFERRED]
- [[OAuthNonInteractiveError]] - `uses` [INFERRED]
- [[TestCallbackHandlerIsolation]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_24