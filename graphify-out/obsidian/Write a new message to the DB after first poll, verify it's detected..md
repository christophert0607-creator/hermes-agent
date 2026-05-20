---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_mcp_serve.py"
type: "rationale"
community: "Community 25"
location: "L1045"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_25
---

# Write a new message to the DB after first poll, verify it's detected.

## Connections
- [[.test_poll_detects_new_message_after_db_write()]] - `rationale_for` [EXTRACTED]
- [[EventBridge]] - `uses` [INFERRED]
- [[QueueEvent]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_25