---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_oauth.py"
type: "rationale"
community: "Community 24"
location: "L409"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_24
---

# With cached tokens, non-interactive mode logs no 'no cached tokens' warning.

## Connections
- [[.test_noninteractive_with_cached_tokens_no_warning()]] - `rationale_for` [EXTRACTED]
- [[HermesTokenStorage]] - `uses` [INFERRED]
- [[OAuthNonInteractiveError]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_24