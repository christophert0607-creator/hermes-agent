---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_whatsapp_reply_prefix.py"
type: "rationale"
community: "Community 0"
location: "L27"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# whatsapp.reply_prefix in config.yaml sets PlatformConfig.extra.

## Connections
- [[.test_reply_prefix_bridged_from_yaml()]] - `rationale_for` [EXTRACTED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[WhatsAppAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0