---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_mattermost.py"
type: "rationale"
community: "Community 0"
location: "L509"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# send_image should download the URL, upload via /api/v4/files, then post.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[MattermostAdapter]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0