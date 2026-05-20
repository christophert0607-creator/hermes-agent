---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_network_reconnect.py"
type: "rationale"
community: "Community 0"
location: "L145"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# After MAX_NETWORK_RETRIES attempts, the adapter should set a fatal error     rat

## Connections
- [[PlatformConfig]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[test_reconnect_triggers_fatal_after_max_retries()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0