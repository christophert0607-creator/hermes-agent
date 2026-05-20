---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/honcho_plugin/test_session.py"
type: "rationale"
community: "Community 3"
location: "L353"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_3
---

# Explicit peerName in config must not be replaced by gateway user_id.

## Connections
- [[.test_explicit_peer_name_not_overridden_by_user_id()]] - `rationale_for` [EXTRACTED]
- [[HonchoClientConfig]] - `uses` [INFERRED]
- [[HonchoSession]] - `uses` [INFERRED]
- [[HonchoSessionManager]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_3