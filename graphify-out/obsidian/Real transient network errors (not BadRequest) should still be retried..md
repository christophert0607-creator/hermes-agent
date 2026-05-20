---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_thread_fallback.py"
type: "rationale"
community: "Community 0"
location: "L160"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Real transient network errors (not BadRequest) should still be retried.

## Connections
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[test_send_retries_network_errors_normally()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0