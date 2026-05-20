---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/voice_mode.py"
type: "code"
community: "Community 27"
location: "L248"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_27
---

# TermuxAudioRecorder

## Connections
- [[.__init__()_205]] - `method` [EXTRACTED]
- [[._stop_termux_recording()]] - `method` [EXTRACTED]
- [[.cancel()_1]] - `method` [EXTRACTED]
- [[.shutdown()_13]] - `method` [EXTRACTED]
- [[.start()_7]] - `method` [EXTRACTED]
- [[.stop()_6]] - `method` [EXTRACTED]
- [[Brief dips below threshold during speech should NOT reset speech tracking.]] - `uses` [INFERRED]
- [[Bug _on_silence_stop was readwritten without lock in audio callback.]] - `uses` [INFERRED]
- [[Bug proc.wait(timeout) raised TimeoutExpired but process was not killed.]] - `uses` [INFERRED]
- [[Bug stream.start() failure left stream unclosed.]] - `uses` [INFERRED]
- [[Create a minimal valid WAV file (1 second of silence at 16kHz).]] - `uses` [INFERRED]
- [[Device query failure without PULSE_SERVER should block.]] - `uses` [INFERRED]
- [[Mock _import_audio to return (mock_sd, real_np) so lazy imports work.]] - `uses` [INFERRED]
- [[No SSH, Docker, or WSL — should be available.]] - `uses` [INFERRED]
- [[Recorder backend that uses TermuxAPI microphone capture commands.]] - `rationale_for` [EXTRACTED]
- [[Redirect _TEMP_DIR to a temporary path.]] - `uses` [INFERRED]
- [[SSH environment should block voice mode.]] - `uses` [INFERRED]
- [[TestAudioLevelIndicator]] - `uses` [INFERRED]
- [[TestAudioRecorder]] - `uses` [INFERRED]
- [[TestAudioRecorderCancel]] - `uses` [INFERRED]
- [[TestAudioRecorderProperties]] - `uses` [INFERRED]
- [[TestAudioRecorderStop]] - `uses` [INFERRED]
- [[TestCheckVoiceRequirements]] - `uses` [INFERRED]
- [[TestCleanupTempRecordings]] - `uses` [INFERRED]
- [[TestConfigurableSilenceParams]] - `uses` [INFERRED]
- [[TestContinuousModeFlow]] - `uses` [INFERRED]
- [[TestCreateAudioRecorder]] - `uses` [INFERRED]
- [[TestDetectAudioEnvironment]] - `uses` [INFERRED]
- [[TestPlayAudioFile]] - `uses` [INFERRED]
- [[TestPlayBeep]] - `uses` [INFERRED]
- [[TestPlaybackInterrupt]] - `uses` [INFERRED]
- [[TestSilenceCallbackLock]] - `uses` [INFERRED]
- [[TestSilenceDetection]] - `uses` [INFERRED]
- [[TestStreamLeakOnStartFailure]] - `uses` [INFERRED]
- [[TestSubprocessTimeoutKill]] - `uses` [INFERRED]
- [[TestTermuxAudioRecorder]] - `uses` [INFERRED]
- [[TestTranscribeRecording]] - `uses` [INFERRED]
- [[TestWhisperHallucinationFilter]] - `uses` [INFERRED]
- [[Tests for tools.voice_mode -- all mocked, no real microphone or API calls.]] - `uses` [INFERRED]
- [[Verify continuous mode auto-restart after transcription or silence.]] - `uses` [INFERRED]
- [[Verify current_rms property updates in real-time for UI feedback.]] - `uses` [INFERRED]
- [[Verify that TTS playback can be interrupted.]] - `uses` [INFERRED]
- [[Verify that silence detection params can be configured.]] - `uses` [INFERRED]
- [[WSL device query failure should not block if PULSE_SERVER is set.]] - `uses` [INFERRED]
- [[WSL with PULSE_SERVER set should NOT block voice mode.]] - `uses` [INFERRED]
- [[WSL without PULSE_SERVER should block voice mode.]] - `uses` [INFERRED]
- [[create_audio_recorder()]] - `calls` [INFERRED]
- [[voice_mode.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_27