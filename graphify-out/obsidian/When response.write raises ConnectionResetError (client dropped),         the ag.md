---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_sse_agent_cancel.py"
type: "rationale"
community: "Community 0"
location: "L46"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# When response.write raises ConnectionResetError (client dropped),         the ag

## Connections
- [[.test_agent_task_cancelled_on_client_disconnect()]] - `rationale_for` [EXTRACTED]
- [[APIServerAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0