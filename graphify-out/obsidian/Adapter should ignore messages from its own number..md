---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_sms.py"
type: "rationale"
community: "Community 0"
location: "L127"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Adapter should ignore messages from its own number.

## Connections
- [[HomeChannel]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SmsAdapter]] - `uses` [INFERRED]
- [[TestSmsEchoPrevention]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0