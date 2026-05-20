---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_email.py"
type: "rationale"
community: "Community 0"
location: "L1001"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Test the standalone _send_email function in send_message_tool.

## Connections
- [[EmailAdapter]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[TestSendEmailStandalone]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0