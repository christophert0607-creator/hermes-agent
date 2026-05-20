---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_voice_mode.py"
type: "rationale"
community: "Community 27"
location: "L1166"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_27
---

# Bug: stream.start() failure left stream unclosed.

## Connections
- [[AudioRecorder]] - `uses` [INFERRED]
- [[TermuxAudioRecorder]] - `uses` [INFERRED]
- [[TestStreamLeakOnStartFailure]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_27