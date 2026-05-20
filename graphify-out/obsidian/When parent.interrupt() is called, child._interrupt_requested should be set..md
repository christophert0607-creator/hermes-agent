---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_interrupt_propagation.py"
type: "rationale"
community: "Community 1"
location: "L26"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_1
---

# When parent.interrupt() is called, child._interrupt_requested should be set.

## Connections
- [[.test_parent_interrupt_sets_child_flag()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_1