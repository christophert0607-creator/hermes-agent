---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session.py"
type: "rationale"
community: "Community 0"
location: "L796"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Regression: /reset must access _entries, not _sessions.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[HomeChannel]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]
- [[TestSessionStoreEntriesAttribute]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0