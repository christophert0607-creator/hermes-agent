---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_ws_auth_retry.py"
type: "rationale"
community: "Community 1"
location: "L117"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# A SyncError with M_UNKNOWN_TOKEN should stop syncing.

## Connections
- [[.test_unknown_token_sync_error_stops_loop()]] - `rationale_for` [EXTRACTED]
- [[MatrixAdapter]] - `uses` [INFERRED]
- [[MattermostAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1