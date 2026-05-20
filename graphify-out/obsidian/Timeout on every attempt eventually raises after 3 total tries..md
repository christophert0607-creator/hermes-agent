---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_media_download_retry.py"
type: "rationale"
community: "Community 0"
location: "L645"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Timeout on every attempt eventually raises after 3 total tries.

## Connections
- [[.test_raises_after_max_retries()]] - `rationale_for` [EXTRACTED]
- [[MattermostAdapter]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0