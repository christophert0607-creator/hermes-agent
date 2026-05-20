---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_api_server_bind_guard.py"
type: "rationale"
community: "Community 231"
location: "L86"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_231
---

# Unresolvable hostnames should require an API key (fail closed).

## Connections
- [[.test_dns_failure_fails_closed()]] - `rationale_for` [EXTRACTED]
- [[APIServerAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_231