---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_email.py"
type: "rationale"
community: "Community 0"
location: "L829"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# SMTP connection failure returns False.

## Connections
- [[.test_connect_smtp_failure()]] - `rationale_for` [EXTRACTED]
- [[EmailAdapter]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0