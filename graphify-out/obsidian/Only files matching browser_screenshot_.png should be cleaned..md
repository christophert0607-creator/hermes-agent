---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_send_image_file.py"
type: "rationale"
community: "Community 0"
location: "L411"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Only files matching browser_screenshot_*.png should be cleaned.

## Connections
- [[.test_cleanup_ignores_non_screenshot_files()]] - `rationale_for` [EXTRACTED]
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[DiscordAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0