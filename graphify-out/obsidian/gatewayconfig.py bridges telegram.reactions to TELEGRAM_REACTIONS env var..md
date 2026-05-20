---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_reactions.py"
type: "rationale"
community: "Community 0"
location: "L236"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# gateway/config.py bridges telegram.reactions to TELEGRAM_REACTIONS env var.

## Connections
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[ProcessingOutcome]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[test_config_bridges_telegram_reactions()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0