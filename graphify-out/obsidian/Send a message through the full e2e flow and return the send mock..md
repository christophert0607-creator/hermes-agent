---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/e2e/conftest.py"
type: "rationale"
community: "Community 0"
location: "L234"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Send a message through the full e2e flow and return the send mock.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[send_and_capture()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0