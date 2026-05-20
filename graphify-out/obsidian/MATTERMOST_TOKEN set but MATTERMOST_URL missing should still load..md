---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_mattermost.py"
type: "rationale"
community: "Community 0"
location: "L76"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# MATTERMOST_TOKEN set but MATTERMOST_URL missing should still load.

## Connections
- [[.test_mattermost_url_warning_without_url()]] - `rationale_for` [EXTRACTED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[MattermostAdapter]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0