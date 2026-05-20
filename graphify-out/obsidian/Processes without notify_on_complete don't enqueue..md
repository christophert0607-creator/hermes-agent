---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_notify_on_complete.py"
type: "rationale"
community: "Community 13"
location: "L77"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_13
---

# Processes without notify_on_complete don't enqueue.

## Connections
- [[.test_move_to_finished_no_notify()]] - `rationale_for` [EXTRACTED]
- [[ProcessRegistry]] - `uses` [INFERRED]
- [[ProcessSession]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_13