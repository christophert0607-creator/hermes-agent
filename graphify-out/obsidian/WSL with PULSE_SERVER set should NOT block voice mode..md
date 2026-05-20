---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_voice_mode.py"
type: "rationale"
community: "Community 27"
location: "L115"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_27
---

# WSL with PULSE_SERVER set should NOT block voice mode.

## Connections
- [[.test_wsl_with_pulse_allows_voice()]] - `rationale_for` [EXTRACTED]
- [[AudioRecorder]] - `uses` [INFERRED]
- [[TermuxAudioRecorder]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_27