---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_send_image_file.py"
type: "rationale"
community: "Community 0"
location: "L205"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# send_image_file should create discord.File and send to channel.

## Connections
- [[.test_sends_local_image_as_attachment()]] - `rationale_for` [EXTRACTED]
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0