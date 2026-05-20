---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L2790"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# OSError on write is silently caught, returns len(data).

## Connections
- [[.test_write_catches_oserror()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2