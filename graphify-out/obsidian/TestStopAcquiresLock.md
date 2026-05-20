---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_voice_command.py"
type: "code"
community: "Community 0"
location: "L1480"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_0
---

# TestStopAcquiresLock

## Connections
- [[.test_stop_clears_under_lock()]] - `method` [EXTRACTED]
- [[.test_stop_does_not_deadlock_with_on_packet()]] - `method` [EXTRACTED]
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[VoiceReceiver]] - `uses` [INFERRED]
- [[stop() must acquire _lock before clearing buffersstate.]] - `rationale_for` [EXTRACTED]
- [[test_voice_command.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_0