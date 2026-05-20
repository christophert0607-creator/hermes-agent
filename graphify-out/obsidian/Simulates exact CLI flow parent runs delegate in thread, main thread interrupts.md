---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_interrupt_propagation.py"
type: "rationale"
community: "Community 1"
location: "L119"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_1
---

# Simulates exact CLI flow: parent runs delegate in thread, main thread interrupts

## Connections
- [[.test_concurrent_interrupt_propagation()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_1