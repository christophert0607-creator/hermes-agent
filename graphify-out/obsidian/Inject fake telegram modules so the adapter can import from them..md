---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_thread_fallback.py"
type: "rationale"
community: "Community 0"
location: "L60"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Inject fake telegram modules so the adapter can import from them.

## Connections
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[_inject_fake_telegram()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0