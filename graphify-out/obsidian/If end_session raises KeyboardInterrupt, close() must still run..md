---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_exit_cleanup_interrupt.py"
type: "rationale"
community: "Community 373"
location: "L20"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_373
---

# If end_session raises KeyboardInterrupt, close() must still run.

## Connections
- [[.test_keyboard_interrupt_in_end_session_does_not_skip_close()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/EXTRACTED #community/Community_373