---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session_race_guard.py"
type: "rationale"
community: "Community 0"
location: "L101"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# If _handle_message_with_agent returns normally, the sentinel     must be removed

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_sentinel_cleaned_up_after_handler_returns()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0