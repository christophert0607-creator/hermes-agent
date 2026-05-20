---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_opus.py"
type: "rationale"
community: "Community 0"
location: "L33"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Opus decode failure must log the error, not silently return.

## Connections
- [[.test_opus_decode_error_logged()]] - `rationale_for` [EXTRACTED]
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[VoiceReceiver]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0