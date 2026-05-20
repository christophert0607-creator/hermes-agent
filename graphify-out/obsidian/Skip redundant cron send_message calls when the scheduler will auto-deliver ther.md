---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/send_message_tool.py"
type: "rationale"
community: "Community 0"
location: "L286"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Skip redundant cron send_message calls when the scheduler will auto-deliver ther

## Connections
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[BlueBubblesAdapter]] - `uses` [INFERRED]
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[FeishuAdapter]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[WeComAdapter]] - `uses` [INFERRED]
- [[_maybe_skip_cron_duplicate_send()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0