---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_ws_auth_retry.py"
type: "rationale"
community: "Community 1"
location: "L153"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# An exception containing '401' should stop syncing.

## Connections
- [[.test_exception_with_401_stops_loop()]] - `rationale_for` [EXTRACTED]
- [[MatrixAdapter]] - `uses` [INFERRED]
- [[MattermostAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1