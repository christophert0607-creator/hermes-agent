---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_media_download_retry.py"
type: "rationale"
community: "Community 0"
location: "L821"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# 429 on first attempt is retried; 200 on second attempt succeeds.

## Connections
- [[.test_retries_on_429_then_succeeds()_3]] - `rationale_for` [EXTRACTED]
- [[MattermostAdapter]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0