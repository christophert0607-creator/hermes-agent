---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_voice_mode.py"
type: "rationale"
community: "Community 27"
location: "L965"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_27
---

# Verify continuous mode: auto-restart after transcription or silence.

## Connections
- [[AudioRecorder]] - `uses` [INFERRED]
- [[TermuxAudioRecorder]] - `uses` [INFERRED]
- [[TestContinuousModeFlow]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_27