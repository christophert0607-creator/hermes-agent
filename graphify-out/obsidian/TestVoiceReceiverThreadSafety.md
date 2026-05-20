---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_voice_command.py"
type: "code"
community: "Community 0"
location: "L1080"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_0
---

# TestVoiceReceiverThreadSafety

## Connections
- [[._make_receiver()_1]] - `method` [EXTRACTED]
- [[.test_check_silence_holds_lock()]] - `method` [EXTRACTED]
- [[.test_concurrent_buffer_access_safe()]] - `method` [EXTRACTED]
- [[.test_on_packet_buffer_write_holds_lock()]] - `method` [EXTRACTED]
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[Verify that VoiceReceiver buffer access is protected by lock.]] - `rationale_for` [EXTRACTED]
- [[VoiceReceiver]] - `uses` [INFERRED]
- [[test_voice_command.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_0