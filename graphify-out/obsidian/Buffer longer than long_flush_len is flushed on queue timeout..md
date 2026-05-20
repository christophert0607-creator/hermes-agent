---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_voice_command.py"
type: "rationale"
community: "Community 0"
location: "L1451"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Buffer longer than long_flush_len is flushed on queue timeout.

## Connections
- [[.test_long_buffer_flushed_on_timeout()]] - `rationale_for` [EXTRACTED]
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[VoiceReceiver]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0