---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_voice_mode.py"
type: "rationale"
community: "Community 27"
location: "L1183"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_27
---

# Bug: _on_silence_stop was read/written without lock in audio callback.

## Connections
- [[AudioRecorder]] - `uses` [INFERRED]
- [[TermuxAudioRecorder]] - `uses` [INFERRED]
- [[TestSilenceCallbackLock]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_27