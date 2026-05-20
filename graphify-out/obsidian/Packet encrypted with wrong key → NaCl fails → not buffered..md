---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/integration/test_voice_channel_flow.py"
type: "rationale"
community: "Community 59"
location: "L115"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_59
---

# Packet encrypted with wrong key → NaCl fails → not buffered.

## Connections
- [[.test_wrong_key_packet_dropped()]] - `rationale_for` [EXTRACTED]
- [[VoiceReceiver]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_59