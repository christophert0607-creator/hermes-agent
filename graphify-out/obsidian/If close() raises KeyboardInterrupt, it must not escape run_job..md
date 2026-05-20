---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_exit_cleanup_interrupt.py"
type: "rationale"
community: "Community 373"
location: "L48"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_373
---

# If close() raises KeyboardInterrupt, it must not escape run_job.

## Connections
- [[.test_keyboard_interrupt_in_close_does_not_propagate()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/EXTRACTED #community/Community_373