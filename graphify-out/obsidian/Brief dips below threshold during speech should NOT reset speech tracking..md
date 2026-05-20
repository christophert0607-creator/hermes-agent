---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_voice_mode.py"
type: "rationale"
community: "Community 27"
location: "L841"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_27
---

# Brief dips below threshold during speech should NOT reset speech tracking.

## Connections
- [[.test_micro_pause_tolerance_during_speech()]] - `rationale_for` [EXTRACTED]
- [[AudioRecorder]] - `uses` [INFERRED]
- [[TermuxAudioRecorder]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_27