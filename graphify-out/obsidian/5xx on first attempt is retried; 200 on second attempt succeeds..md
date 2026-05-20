---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_media_download_retry.py"
type: "rationale"
community: "Community 0"
location: "L842"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# 5xx on first attempt is retried; 200 on second attempt succeeds.

## Connections
- [[.test_retries_on_500_then_succeeds()_1]] - `rationale_for` [EXTRACTED]
- [[MattermostAdapter]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0