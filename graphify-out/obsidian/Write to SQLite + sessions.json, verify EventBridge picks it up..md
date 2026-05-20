---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_mcp_serve.py"
type: "rationale"
community: "Community 25"
location: "L935"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_25
---

# Write to SQLite + sessions.json, verify EventBridge picks it up.

## Connections
- [[.test_poll_detects_new_messages()]] - `rationale_for` [EXTRACTED]
- [[EventBridge]] - `uses` [INFERRED]
- [[QueueEvent]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_25