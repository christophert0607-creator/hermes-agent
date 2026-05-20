---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_conflict.py"
type: "rationale"
community: "Community 0"
location: "L67"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# A single 409 should trigger a retry, not an immediate fatal error.

## Connections
- [[PlatformConfig]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[test_polling_conflict_retries_before_fatal()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0