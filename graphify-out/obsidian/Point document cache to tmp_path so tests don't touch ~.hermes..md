---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_slack.py"
type: "rationale"
community: "Community 0"
location: "L85"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Point document cache to tmp_path so tests don't touch ~/.hermes.

## Connections
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]
- [[_redirect_cache()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0