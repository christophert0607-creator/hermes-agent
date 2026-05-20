---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_mcp_oauth.py"
type: "rationale"
community: "Community 24"
location: "L367"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_24
---

# _wait_for_callback() must never call input() — it raises instead.

## Connections
- [[HermesTokenStorage]] - `uses` [INFERRED]
- [[OAuthNonInteractiveError]] - `uses` [INFERRED]
- [[TestWaitForCallbackNoBlocking]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_24