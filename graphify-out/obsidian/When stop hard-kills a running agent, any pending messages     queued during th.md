---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session_race_guard.py"
type: "rationale"
community: "Community 0"
location: "L300"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# When /stop hard-kills a running agent, any pending messages     queued during th

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_stop_clears_pending_messages()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0