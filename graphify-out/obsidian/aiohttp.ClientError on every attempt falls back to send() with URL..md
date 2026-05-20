---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_media_download_retry.py"
type: "rationale"
community: "Community 0"
location: "L879"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# aiohttp.ClientError on every attempt falls back to send() with URL.

## Connections
- [[.test_falls_back_on_client_error()]] - `rationale_for` [EXTRACTED]
- [[MattermostAdapter]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0