---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_whatsapp_reply_prefix.py"
type: "rationale"
community: "Community 0"
location: "L24"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Test that whatsapp.reply_prefix in config.yaml flows into PlatformConfig.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[TestConfigYamlBridging]] - `rationale_for` [EXTRACTED]
- [[WhatsAppAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0