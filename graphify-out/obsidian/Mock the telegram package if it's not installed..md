---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_reply_mode.py"
type: "rationale"
community: "Community 0"
location: "L18"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Mock the telegram package if it's not installed.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[_ensure_telegram_mock()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0