---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_conflict.py"
type: "rationale"
community: "Community 0"
location: "L129"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# After exhausting retries, the conflict should become fatal.

## Connections
- [[PlatformConfig]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[test_polling_conflict_becomes_fatal_after_retries()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0