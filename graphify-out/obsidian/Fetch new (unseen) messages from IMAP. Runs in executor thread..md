---
source_file: "/home/tsukii0607/.hermes/hermes-agent/gateway/platforms/email.py"
type: "rationale"
community: "Community 0"
location: "L340"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Fetch new (unseen) messages from IMAP. Runs in executor thread.

## Connections
- [[._fetch_new_messages()]] - `rationale_for` [EXTRACTED]
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0