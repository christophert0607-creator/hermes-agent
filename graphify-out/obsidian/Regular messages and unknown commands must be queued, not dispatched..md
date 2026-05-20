---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_command_bypass_active_session.py"
type: "rationale"
community: "Community 0"
location: "L186"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Regular messages and unknown commands must be queued, not dispatched.

## Connections
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[TestNonBypassStillQueued]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0