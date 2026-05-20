---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_network.py"
type: "rationale"
community: "Community 0"
location: "L146"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Primary path fails → try fallback IPs → stick to whichever works.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[TestFallbackTransport]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0