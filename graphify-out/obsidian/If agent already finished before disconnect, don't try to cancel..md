---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_sse_agent_cancel.py"
type: "rationale"
community: "Community 0"
location: "L160"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# If agent already finished before disconnect, don't try to cancel.

## Connections
- [[.test_already_done_task_not_cancelled_on_disconnect()]] - `rationale_for` [EXTRACTED]
- [[APIServerAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0