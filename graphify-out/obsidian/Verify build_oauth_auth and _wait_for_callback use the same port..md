---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_oauth.py"
type: "rationale"
community: "Community 24"
location: "L300"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_24
---

# Verify build_oauth_auth and _wait_for_callback use the same port.

## Connections
- [[HermesTokenStorage]] - `uses` [INFERRED]
- [[OAuthNonInteractiveError]] - `uses` [INFERRED]
- [[TestOAuthPortSharing]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_24