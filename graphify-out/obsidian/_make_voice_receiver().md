---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py"
type: "code"
community: "Community 59"
location: "L76"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_59
---

# _make_voice_receiver()

## Connections
- [[.test_allowed_user_audio_processed()]] - `calls` [INFERRED]
- [[.test_audio_after_resume_processed()]] - `calls` [INFERRED]
- [[.test_audio_during_pause_ignored()]] - `calls` [INFERRED]
- [[.test_automap_rejects_unallowed_user()]] - `calls` [INFERRED]
- [[.test_bot_ssrc_ignored()]] - `calls` [INFERRED]
- [[.test_corrupted_packet_ignored()]] - `calls` [INFERRED]
- [[.test_dave_real_error_drops()]] - `calls` [INFERRED]
- [[.test_dave_unencrypted_error_passthrough()]] - `calls` [INFERRED]
- [[.test_dave_unknown_ssrc_passthrough()]] - `calls` [INFERRED]
- [[.test_different_ssrcs_separate_buffers()]] - `calls` [INFERRED]
- [[.test_empty_allowlist_allows_all()]] - `calls` [INFERRED]
- [[.test_map_ssrc_overwrites()_1]] - `calls` [INFERRED]
- [[.test_map_ssrc_via_speaking()]] - `calls` [INFERRED]
- [[.test_multiple_packets_accumulate()]] - `calls` [INFERRED]
- [[.test_pause_blocks_during_playback()]] - `calls` [INFERRED]
- [[.test_rejoin_new_ssrc_works()]] - `calls` [INFERRED]
- [[.test_rejoin_without_speaking_event_automap()]] - `calls` [INFERRED]
- [[.test_separate_receivers_independent()]] - `calls` [INFERRED]
- [[.test_single_utterance_flow()]] - `calls` [INFERRED]
- [[.test_speaking_hook_installed()]] - `calls` [INFERRED]
- [[.test_speaking_mapped_audio_processed()]] - `calls` [INFERRED]
- [[.test_stop_cleans_everything()]] - `calls` [INFERRED]
- [[.test_stop_one_doesnt_affect_other()]] - `calls` [INFERRED]
- [[.test_stop_then_new_receiver_clean_state()]] - `calls` [INFERRED]
- [[.test_utterance_with_ssrc_automap()]] - `calls` [INFERRED]
- [[.test_valid_encrypted_packet_buffered()]] - `calls` [INFERRED]
- [[.test_wrong_key_packet_dropped()]] - `calls` [INFERRED]
- [[Create a VoiceReceiver with real secret key.]] - `rationale_for` [EXTRACTED]
- [[test_voice_channel_flow.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_59