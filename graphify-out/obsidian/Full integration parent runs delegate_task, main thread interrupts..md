---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_interrupt_subagent.py"
type: "rationale"
community: "Community 2"
location: "L34"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Full integration: parent runs delegate_task, main thread interrupts.

## Connections
- [[.test_full_delegate_interrupt_flow()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[IterationBudget]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2