---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_api_server_bind_guard.py"
type: "rationale"
community: "Community 231"
location: "L76"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_231
---

# If a hostname resolves to both loopback and non-loopback, it's         network-a

## Connections
- [[.test_hostname_mixed_resolution()]] - `rationale_for` [EXTRACTED]
- [[APIServerAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_231