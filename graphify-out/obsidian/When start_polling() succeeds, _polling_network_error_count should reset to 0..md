---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_network_reconnect.py"
type: "rationale"
community: "Community 0"
location: "L122"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# When start_polling() succeeds, _polling_network_error_count should reset to 0.

## Connections
- [[PlatformConfig]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[test_reconnect_success_resets_error_count()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0