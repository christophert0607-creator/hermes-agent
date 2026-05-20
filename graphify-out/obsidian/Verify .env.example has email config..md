---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_email.py"
type: "rationale"
community: "Community 0"
location: "L362"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Verify .env.example has email config.

## Connections
- [[EmailAdapter]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[TestEnvExample]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0