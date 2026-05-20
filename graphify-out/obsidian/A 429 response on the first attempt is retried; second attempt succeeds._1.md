---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_media_download_retry.py"
type: "rationale"
community: "Community 0"
location: "L277"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# A 429 response on the first attempt is retried; second attempt succeeds.

## Connections
- [[.test_retries_on_429_then_succeeds()_1]] - `rationale_for` [EXTRACTED]
- [[MattermostAdapter]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0