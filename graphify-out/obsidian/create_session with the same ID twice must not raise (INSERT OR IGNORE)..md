---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_hermes_state.py"
type: "rationale"
community: "Community 1"
location: "L1323"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_1
---

# create_session with the same ID twice must not raise (INSERT OR IGNORE).

## Connections
- [[.test_create_session_insert_or_ignore_is_idempotent()]] - `rationale_for` [EXTRACTED]
- [[SessionDB]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_1