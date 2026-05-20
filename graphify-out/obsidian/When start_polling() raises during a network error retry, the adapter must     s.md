---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_network_reconnect.py"
type: "rationale"
community: "Community 0"
location: "L53"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# When start_polling() raises during a network error retry, the adapter must     s

## Connections
- [[PlatformConfig]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[test_reconnect_self_schedules_on_start_polling_failure()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0