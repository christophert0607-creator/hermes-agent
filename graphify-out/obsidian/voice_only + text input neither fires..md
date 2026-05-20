---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_voice_command.py"
type: "rationale"
community: "Community 0"
location: "L285"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# voice_only + text input: neither fires.

## Connections
- [[.test_text_input_voice_only_no_reply()]] - `rationale_for` [EXTRACTED]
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