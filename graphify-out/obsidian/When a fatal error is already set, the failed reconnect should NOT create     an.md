---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_network_reconnect.py"
type: "rationale"
community: "Community 0"
location: "L93"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# When a fatal error is already set, the failed reconnect should NOT create     an

## Connections
- [[PlatformConfig]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[test_reconnect_does_not_self_schedule_when_fatal_error_set()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0