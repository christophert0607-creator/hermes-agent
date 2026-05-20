---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_queue_consumption.py"
type: "rationale"
community: "Community 0"
location: "L49"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Verify /queue stores messages correctly in adapter._pending_messages.

## Connections
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[TestQueueMessageStorage]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0