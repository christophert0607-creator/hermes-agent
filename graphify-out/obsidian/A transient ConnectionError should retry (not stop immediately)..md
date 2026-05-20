---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_ws_auth_retry.py"
type: "rationale"
community: "Community 1"
location: "L81"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# A transient ConnectionError should retry (not stop immediately).

## Connections
- [[.test_transient_error_retries()]] - `rationale_for` [EXTRACTED]
- [[MatrixAdapter]] - `uses` [INFERRED]
- [[MattermostAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1