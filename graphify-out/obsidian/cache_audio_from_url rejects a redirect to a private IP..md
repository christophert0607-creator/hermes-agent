---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_media_download_retry.py"
type: "rationale"
community: "Community 0"
location: "L440"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# cache_audio_from_url rejects a redirect to a private IP.

## Connections
- [[.test_audio_blocks_private_redirect()]] - `rationale_for` [EXTRACTED]
- [[MattermostAdapter]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0