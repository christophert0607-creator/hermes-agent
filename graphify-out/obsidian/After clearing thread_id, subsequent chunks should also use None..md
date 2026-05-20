---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_thread_fallback.py"
type: "rationale"
community: "Community 0"
location: "L212"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# After clearing thread_id, subsequent chunks should also use None.

## Connections
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[test_thread_fallback_only_fires_once()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0