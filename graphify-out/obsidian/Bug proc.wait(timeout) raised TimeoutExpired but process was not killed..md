---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_voice_mode.py"
type: "rationale"
community: "Community 27"
location: "L1147"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_27
---

# Bug: proc.wait(timeout) raised TimeoutExpired but process was not killed.

## Connections
- [[AudioRecorder]] - `uses` [INFERRED]
- [[TermuxAudioRecorder]] - `uses` [INFERRED]
- [[TestSubprocessTimeoutKill]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_27