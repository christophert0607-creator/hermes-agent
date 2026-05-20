---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_reactions.py"
type: "rationale"
community: "Community 0"
location: "L158"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Should handle events without chat_id or message_id gracefully.

## Connections
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[ProcessingOutcome]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[test_on_processing_start_handles_missing_ids()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0