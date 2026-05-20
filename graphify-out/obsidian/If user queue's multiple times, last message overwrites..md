---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_queue_consumption.py"
type: "rationale"
community: "Community 0"
location: "L151"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# If user /queue's multiple times, last message overwrites.

## Connections
- [[.test_multiple_queues_last_one_wins()]] - `rationale_for` [EXTRACTED]
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0