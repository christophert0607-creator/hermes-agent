---
source_file: "/home/tsukii0607/.hermes/hermes-agent/gateway/platforms/email.py"
type: "rationale"
community: "Community 0"
location: "L68"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Return True if this email is from an automated/noreply source.

## Connections
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[_is_automated_sender()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0