---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_api_server_bind_guard.py"
type: "rationale"
community: "Community 0"
location: "L100"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Verify that connect() refuses dangerous configurations.

## Connections
- [[APIServerAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[TestConnectBindGuard]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0