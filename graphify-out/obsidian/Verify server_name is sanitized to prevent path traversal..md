---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_oauth.py"
type: "rationale"
community: "Community 24"
location: "L216"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_24
---

# Verify server_name is sanitized to prevent path traversal.

## Connections
- [[HermesTokenStorage]] - `uses` [INFERRED]
- [[OAuthNonInteractiveError]] - `uses` [INFERRED]
- [[TestPathTraversal]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_24