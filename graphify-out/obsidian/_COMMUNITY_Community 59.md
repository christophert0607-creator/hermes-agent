---
type: community
cohesion: 0.05
members: 78
---

# Community 59

**Cohesion:** 0.05 - loosely connected
**Members:** 78 nodes

## Members
- [[.test_allowed_user_audio_processed()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_audio_after_resume_processed()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_audio_during_pause_ignored()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_automap_rejects_unallowed_user()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_bot_ssrc_ignored()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_corrupted_packet_ignored()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_dave_real_error_drops()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_dave_unencrypted_error_passthrough()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_dave_unknown_ssrc_passthrough()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_different_ssrcs_separate_buffers()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_empty_allowlist_allows_all()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_map_ssrc_overwrites()_1]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_map_ssrc_via_speaking()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_multiple_packets_accumulate()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_pause_blocks_during_playback()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_rejoin_new_ssrc_works()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_rejoin_without_speaking_event_automap()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_separate_receivers_independent()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_single_utterance_flow()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_speaking_hook_installed()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_speaking_mapped_audio_processed()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_stop_cleans_everything()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_stop_one_doesnt_affect_other()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_stop_then_new_receiver_clean_state()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_utterance_with_ssrc_automap()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_valid_encrypted_packet_buffered()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[.test_wrong_key_packet_dropped()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[After SSRC is mapped, audio from that SSRC gets correct user_id.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[After rejoin, user may get new SSRC — still works.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[After stop(), a new receiver starts with empty state.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Allowed user's utterance is returned by check_silence.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Audio arriving after resume is processed normally.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Audio arriving while paused is completely ignored.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Auto-map refuses to map SSRC to user not in allowed list.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Build a real NaCl-encrypted RTP packet matching Discord's format.      Format R]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Corruptedtruncated packet → silently ignored.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Create a VoiceReceiver with real secret key.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[DAVE enabled but SSRC unknown → skip DAVE, buffer audio.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[DAVE raises 'Unencrypted' → use NaCl-decrypted data as-is.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[DAVE raises non-Unencrypted error → packet dropped.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Each guild has independent voice state.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Empty allowed_user_ids means no restriction.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Encrypt packets → buffer → silence → check_silence returns utterance.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[End-to-end encrypt → receive → buffer → silence detect → complete.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[End-to-end real NaCl encrypt → _on_packet decrypt → buffer.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Generate a random 32-byte key.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Integration tests for Discord voice channel audio flow.  Uses real NaCl encrypti]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Leave and rejoin state cleanup and fresh receiver.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Multiple valid packets → buffer grows.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[NaCl decrypt + DAVE passthrough scenarios with real crypto.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[New SPEAKING event for same SSRC overwrites old mapping.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[No SPEAKING event → auto-map sole allowed user → utterance processed.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Only allowed users' audio should be processed.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Packet encrypted with wrong key → NaCl fails → not buffered.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Packet from bot's own SSRC → ignored.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Packets from different SSRCs → separate buffers.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Pause receiver → packets ignored → resume → packets accepted.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Real NaCl encrypted packet → decrypted → buffered.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Receiver pauseresume during TTS playback prevents echo.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Rejoin without SPEAKING event — auto-map sole allowed user.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[SPEAKING event hook correctly maps SSRC to user_id.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[SPEAKING op 5 event maps SSRC to user_id.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Stopping one receiver doesn't affect another.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[TestAuthFiltering]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[TestEchoPreventionFlow]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[TestFullVoiceFlow]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[TestMultiGuildIsolation]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[TestRealNaClDecrypt]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[TestRealNaClWithDAVE]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[TestRejoinFlow]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[TestSPEAKINGHook]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[Two receivers (different guilds) don't interfere.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[_build_encrypted_rtp_packet()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[_make_secret_key()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[_make_voice_receiver()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[start() installs speaking hook on connection.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[stop() clears all state cleanly.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py
- [[test_voice_channel_flow.py]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_59
SORT file.name ASC
```

## Connections to other communities
- 47 edges to [[_COMMUNITY_Community 0]]

## Top bridge nodes
- [[TestFullVoiceFlow]] - degree 8, connects to 1 community
- [[TestRealNaClDecrypt]] - degree 8, connects to 1 community
- [[TestSPEAKINGHook]] - degree 7, connects to 1 community
- [[TestAuthFiltering]] - degree 6, connects to 1 community
- [[TestRealNaClWithDAVE]] - degree 6, connects to 1 community