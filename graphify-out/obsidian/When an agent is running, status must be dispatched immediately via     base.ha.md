---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_status_command.py"
type: "rationale"
community: "Community 0"
location: "L159"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# When an agent is running, /status must be dispatched immediately via     base.ha

## Connections
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_status_command_bypasses_active_session_guard()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0