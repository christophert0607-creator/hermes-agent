---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_media_download_retry.py"
type: "rationale"
community: "Community 0"
location: "L354"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# A 404 (non-retryable) is raised immediately without any retry.

## Connections
- [[.test_non_retryable_4xx_raises_immediately()_1]] - `rationale_for` [EXTRACTED]
- [[MattermostAdapter]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0