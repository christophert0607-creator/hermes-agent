---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/cron/test_scheduler.py"
type: "rationale"
community: "Community 36"
location: "L1133"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_36
---

# advance_next_run must be called before run_job to prevent crash-loop re-fires.

## Connections
- [[.test_advance_called_before_run_job()]] - `rationale_for` [EXTRACTED]
- [[Platform]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_36