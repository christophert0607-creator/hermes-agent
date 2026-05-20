---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_voice_command.py"
type: "rationale"
community: "Community 0"
location: "L1660"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Timeout disconnect notifies runner to clean voice_mode.

## Connections
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[TestVoiceTimeoutCleansRunnerState]] - `rationale_for` [EXTRACTED]
- [[VoiceReceiver]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0