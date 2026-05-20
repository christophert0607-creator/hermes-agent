---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session.py"
type: "rationale"
community: "Community 0"
location: "L822"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# has_any_sessions should use database session_count, not len(_entries).

## Connections
- [[.test_uses_database_count_when_available()]] - `rationale_for` [EXTRACTED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[HomeChannel]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0