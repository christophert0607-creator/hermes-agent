---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_media_download_retry.py"
type: "rationale"
community: "Community 0"
location: "L904"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# 404 is non-retryable (< 500, != 429); send() is called right away.

## Connections
- [[.test_non_retryable_404_falls_back_immediately()]] - `rationale_for` [EXTRACTED]
- [[MattermostAdapter]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0