---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_notify_on_complete.py"
type: "rationale"
community: "Community 13"
location: "L124"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_13
---

# Calling _move_to_finished twice must NOT enqueue two notifications.          Reg

## Connections
- [[.test_move_to_finished_idempotent_no_duplicate()]] - `rationale_for` [EXTRACTED]
- [[ProcessRegistry]] - `uses` [INFERRED]
- [[ProcessSession]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_13