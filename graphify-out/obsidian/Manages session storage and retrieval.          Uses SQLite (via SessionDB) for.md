---
source_file: "/home/tsukii0607/.hermes/hermes-agent/gateway/session.py"
type: "rationale"
community: "Community 0"
location: "L489"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Manages session storage and retrieval.          Uses SQLite (via SessionDB) for

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[HomeChannel]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionResetPolicy]] - `uses` [INFERRED]
- [[SessionStore]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0