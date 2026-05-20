---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_email.py"
type: "rationale"
community: "Community 0"
location: "L858"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Test IMAP message fetching logic.

## Connections
- [[EmailAdapter]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[TestFetchNewMessages]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0