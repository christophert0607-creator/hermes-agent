---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_whatsapp_reply_prefix.py"
type: "rationale"
community: "Community 0"
location: "L56"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Without whatsapp section, no reply_prefix is set.

## Connections
- [[.test_no_whatsapp_section_no_extra()]] - `rationale_for` [EXTRACTED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[WhatsAppAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0