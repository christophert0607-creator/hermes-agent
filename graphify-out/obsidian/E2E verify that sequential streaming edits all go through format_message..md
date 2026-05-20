---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_slack.py"
type: "rationale"
community: "Community 0"
location: "L869"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# E2E: verify that sequential streaming edits all go through format_message.

## Connections
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]
- [[TestEditMessageStreamingPipeline]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0