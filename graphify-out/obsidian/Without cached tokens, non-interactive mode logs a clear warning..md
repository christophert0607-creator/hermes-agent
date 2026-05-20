---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_oauth.py"
type: "rationale"
community: "Community 24"
location: "L389"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_24
---

# Without cached tokens, non-interactive mode logs a clear warning.

## Connections
- [[.test_noninteractive_without_cached_tokens_warns()]] - `rationale_for` [EXTRACTED]
- [[HermesTokenStorage]] - `uses` [INFERRED]
- [[OAuthNonInteractiveError]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_24