---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_thread_fallback.py"
type: "rationale"
community: "Community 0"
location: "L243"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Telegram flood control should back off and retry instead of failing fast.

## Connections
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[test_send_retries_retry_after_errors()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0