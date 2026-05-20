---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_email.py"
type: "rationale"
community: "Community 0"
location: "L1061"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Verify SMTP connections are closed even when send_message raises.

## Connections
- [[EmailAdapter]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[TestSmtpConnectionCleanup]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0