---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_interrupt_key_match.py"
type: "rationale"
community: "Community 0"
location: "L104"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# handle_message stores pending messages under session_key, not chat_id.

## Connections
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0