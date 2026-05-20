---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_thread_fallback.py"
type: "rationale"
community: "Community 0"
location: "L117"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Non-thread BadRequest errors should NOT be retried — they fail immediately.

## Connections
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[test_send_raises_on_other_bad_request()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0