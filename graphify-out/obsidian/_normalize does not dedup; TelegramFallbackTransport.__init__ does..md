---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_network.py"
type: "rationale"
community: "Community 0"
location: "L111"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# _normalize does not dedup; TelegramFallbackTransport.__init__ does.

## Connections
- [[.test_deduplication_happens_at_transport_level()]] - `rationale_for` [EXTRACTED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0