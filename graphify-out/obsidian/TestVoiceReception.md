---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_voice_command.py"
type: "code"
community: "Community 26"
location: "L2071"
tags:
  - graphify/code
  - graphify/EXTRACTED
  - community/Community_26
---

# TestVoiceReception

## Connections
- [[._inject_mock_decoder()]] - `method` [EXTRACTED]
- [[._make_receiver_with_nacl()]] - `method` [EXTRACTED]
- [[.test_automap_multiple_allowed_users_no_map()]] - `method` [EXTRACTED]
- [[.test_automap_no_allowlist_single_member()]] - `method` [EXTRACTED]
- [[.test_automap_only_bot_in_channel()]] - `method` [EXTRACTED]
- [[.test_automap_persists_across_calls()]] - `method` [EXTRACTED]
- [[.test_automap_single_allowed_user()]] - `method` [EXTRACTED]
- [[.test_automap_unallowed_user_rejected()]] - `method` [EXTRACTED]
- [[.test_known_ssrc_recent_audio_waits()]] - `method` [EXTRACTED]
- [[.test_known_ssrc_returns_completed()]] - `method` [EXTRACTED]
- [[.test_known_ssrc_short_buffer_ignored()]] - `method` [EXTRACTED]
- [[.test_on_packet_bot_own_ssrc_ignored()]] - `method` [EXTRACTED]
- [[.test_on_packet_dave_known_user_decrypt_ok()]] - `method` [EXTRACTED]
- [[.test_on_packet_dave_other_error_drops()]] - `method` [EXTRACTED]
- [[.test_on_packet_dave_unencrypted_error_passthrough()]] - `method` [EXTRACTED]
- [[.test_on_packet_dave_unknown_ssrc_passthrough()]] - `method` [EXTRACTED]
- [[.test_on_packet_multiple_ssrcs_separate_buffers()]] - `method` [EXTRACTED]
- [[.test_on_packet_no_dave_direct_decode()]] - `method` [EXTRACTED]
- [[.test_paused_receiver_ignores_packets()]] - `method` [EXTRACTED]
- [[.test_resumed_receiver_accepts_packets()]] - `method` [EXTRACTED]
- [[.test_stale_unknown_buffer_discarded()]] - `method` [EXTRACTED]
- [[.test_unknown_ssrc_late_speaking_event()]] - `method` [EXTRACTED]
- [[.test_unknown_ssrc_no_automap_no_completed()]] - `method` [EXTRACTED]
- [[Audio reception SSRC mapping, DAVE passthrough, buffer lifecycle.]] - `rationale_for` [EXTRACTED]
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[VoiceReceiver]] - `uses` [INFERRED]
- [[test_voice_command.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/EXTRACTED #community/Community_26