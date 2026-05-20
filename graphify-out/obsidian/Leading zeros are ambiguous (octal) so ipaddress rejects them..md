---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_network.py"
type: "rationale"
community: "Community 0"
location: "L103"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Leading zeros are ambiguous (octal?) so ipaddress rejects them.

## Connections
- [[.test_rejects_leading_zeros()]] - `rationale_for` [EXTRACTED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0