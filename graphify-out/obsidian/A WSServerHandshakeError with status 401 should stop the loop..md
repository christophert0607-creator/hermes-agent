---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_ws_auth_retry.py"
type: "rationale"
community: "Community 1"
location: "L23"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# A WSServerHandshakeError with status 401 should stop the loop.

## Connections
- [[.test_401_handshake_stops_reconnect()]] - `rationale_for` [EXTRACTED]
- [[MatrixAdapter]] - `uses` [INFERRED]
- [[MattermostAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1