---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_media_download_retry.py"
type: "rationale"
community: "Community 0"
location: "L385"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# cache_image_from_url / cache_audio_from_url must reject redirects     that land

## Connections
- [[MattermostAdapter]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]
- [[TestSSRFRedirectGuard]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0