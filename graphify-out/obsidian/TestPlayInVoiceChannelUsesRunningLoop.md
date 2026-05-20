---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_voice_command.py"
type: "code"
community: "Community 0"
location: "L1614"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_0
---

# TestPlayInVoiceChannelUsesRunningLoop

## Connections
- [[.test_source_uses_get_running_loop()]] - `method` [EXTRACTED]
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[VoiceReceiver]] - `uses` [INFERRED]
- [[play_in_voice_channel must use asyncio.get_running_loop().]] - `rationale_for` [EXTRACTED]
- [[test_voice_command.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_0