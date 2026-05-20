---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py"
type: "rationale"
community: "Community 59"
location: "L169"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_59
---

# DAVE enabled but SSRC unknown → skip DAVE, buffer audio.

## Connections
- [[.test_dave_unknown_ssrc_passthrough()]] - `rationale_for` [EXTRACTED]
- [[VoiceReceiver]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_59