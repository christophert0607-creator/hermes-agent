---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_voice_mode.py"
type: "rationale"
community: "Community 27"
location: "L141"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_27
---

# WSL device query failure should not block if PULSE_SERVER is set.

## Connections
- [[.test_wsl_device_query_fails_with_pulse_continues()]] - `rationale_for` [EXTRACTED]
- [[AudioRecorder]] - `uses` [INFERRED]
- [[TermuxAudioRecorder]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_27