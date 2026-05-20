---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_whatsapp_reply_prefix.py"
type: "rationale"
community: "Community 0"
location: "L42"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Empty string reply_prefix disables the header.

## Connections
- [[.test_empty_reply_prefix_bridged()]] - `rationale_for` [EXTRACTED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[WhatsAppAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0