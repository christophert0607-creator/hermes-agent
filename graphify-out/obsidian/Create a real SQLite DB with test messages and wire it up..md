---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_mcp_serve.py"
type: "rationale"
community: "Community 25"
location: "L172"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_25
---

# Create a real SQLite DB with test messages and wire it up.

## Connections
- [[EventBridge]] - `uses` [INFERRED]
- [[QueueEvent]] - `uses` [INFERRED]
- [[mock_session_db()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_25