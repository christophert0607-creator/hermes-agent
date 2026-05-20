---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_reactions.py"
type: "rationale"
community: "Community 0"
location: "L89"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# _set_reaction should call bot.set_message_reaction with correct args.

## Connections
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[ProcessingOutcome]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[test_set_reaction_calls_bot_api()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0