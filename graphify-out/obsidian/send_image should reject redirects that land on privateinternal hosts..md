---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_slack.py"
type: "rationale"
community: "Community 0"
location: "L1594"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# send_image should reject redirects that land on private/internal hosts.

## Connections
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]
- [[TestSendImageSSRFGuards]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0