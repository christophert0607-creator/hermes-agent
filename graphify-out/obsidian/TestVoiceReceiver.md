---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_voice_command.py"
type: "code"
community: "Community 26"
location: "L493"
tags:
  - graphify/code
  - graphify/EXTRACTED
  - community/Community_26
---

# TestVoiceReceiver

## Connections
- [[._make_receiver()]] - `method` [EXTRACTED]
- [[.test_check_silence_empty()]] - `method` [EXTRACTED]
- [[.test_check_silence_ignores_recent_audio()]] - `method` [EXTRACTED]
- [[.test_check_silence_ignores_short_buffer()]] - `method` [EXTRACTED]
- [[.test_check_silence_returns_completed_utterance()]] - `method` [EXTRACTED]
- [[.test_check_silence_unknown_user_discarded()]] - `method` [EXTRACTED]
- [[.test_initial_state()]] - `method` [EXTRACTED]
- [[.test_map_ssrc()]] - `method` [EXTRACTED]
- [[.test_map_ssrc_overwrites()]] - `method` [EXTRACTED]
- [[.test_on_packet_skips_non_rtp()]] - `method` [EXTRACTED]
- [[.test_on_packet_skips_short_data()]] - `method` [EXTRACTED]
- [[.test_on_packet_skips_when_not_running()]] - `method` [EXTRACTED]
- [[.test_on_packet_skips_when_paused()]] - `method` [EXTRACTED]
- [[.test_pause_resume()]] - `method` [EXTRACTED]
- [[.test_stale_buffer_discarded()]] - `method` [EXTRACTED]
- [[.test_start_sets_running()]] - `method` [EXTRACTED]
- [[.test_stop_clears_state()]] - `method` [EXTRACTED]
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[Test VoiceReceiver silence detection, SSRC mapping, and lifecycle.]] - `rationale_for` [EXTRACTED]
- [[VoiceReceiver]] - `uses` [INFERRED]
- [[test_voice_command.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/EXTRACTED #community/Community_26