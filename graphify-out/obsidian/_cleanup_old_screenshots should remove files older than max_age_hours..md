---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_send_image_file.py"
type: "rationale"
community: "Community 0"
location: "L369"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# _cleanup_old_screenshots should remove files older than max_age_hours.

## Connections
- [[.test_cleanup_removes_old_screenshots()]] - `rationale_for` [EXTRACTED]
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0