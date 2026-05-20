---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_email.py"
type: "rationale"
community: "Community 0"
location: "L967"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# _check_inbox should fetch and dispatch new messages.

## Connections
- [[.test_check_inbox_dispatches_messages()]] - `rationale_for` [EXTRACTED]
- [[EmailAdapter]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0