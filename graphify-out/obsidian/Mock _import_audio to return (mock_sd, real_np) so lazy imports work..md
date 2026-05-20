---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_voice_mode.py"
type: "rationale"
community: "Community 27"
location: "L44"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_27
---

# Mock _import_audio to return (mock_sd, real_np) so lazy imports work.

## Connections
- [[AudioRecorder]] - `uses` [INFERRED]
- [[TermuxAudioRecorder]] - `uses` [INFERRED]
- [[mock_sd()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_27