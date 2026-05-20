---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_async_memory_flush.py"
type: "rationale"
community: "Community 0"
location: "L46"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# _is_session_expired should detect expiry from entry alone.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionResetPolicy]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]
- [[TestIsSessionExpired]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0