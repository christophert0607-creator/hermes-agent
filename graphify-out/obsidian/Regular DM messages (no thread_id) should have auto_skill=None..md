---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_dm_topics.py"
type: "rationale"
community: "Community 0"
location: "L482"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Regular DM messages (no thread_id) should have auto_skill=None.

## Connections
- [[MessageType]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[test_build_message_event_no_auto_skill_without_thread()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0