---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_command_bypass_active_session.py"
type: "rationale"
community: "Community 0"
location: "L303"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Telegram appends @botname to commands. The bypass must still work.

## Connections
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[TestBypassWithBotnameSuffix]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0