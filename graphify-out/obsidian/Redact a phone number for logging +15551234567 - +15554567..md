---
source_file: "/home/tsukii0607/.hermes/hermes-agent/gateway/platforms/sms.py"
type: "rationale"
community: "Community 0"
location: "L45"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Redact a phone number for logging: +15551234567 -> +1555***4567.

## Connections
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[_redact_phone()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0