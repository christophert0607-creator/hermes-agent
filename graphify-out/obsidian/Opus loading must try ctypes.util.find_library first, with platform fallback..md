---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_discord_opus.py"
type: "rationale"
community: "Community 0"
location: "L7"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Opus loading must try ctypes.util.find_library first, with platform fallback.

## Connections
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[TestOpusFindLibrary]] - `rationale_for` [EXTRACTED]
- [[VoiceReceiver]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0