---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_media_download_retry.py"
type: "rationale"
community: "Community 0"
location: "L85"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# A clean 200 response caches the image and returns a path.

## Connections
- [[.test_success_on_first_attempt()]] - `rationale_for` [EXTRACTED]
- [[MattermostAdapter]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0