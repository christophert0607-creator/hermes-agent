---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_media_download_retry.py"
type: "rationale"
community: "Community 0"
location: "L860"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Three consecutive 500s exhaust retries; falls back to send() with URL text.

## Connections
- [[.test_falls_back_to_text_after_max_retries_on_5xx()]] - `rationale_for` [EXTRACTED]
- [[MattermostAdapter]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0