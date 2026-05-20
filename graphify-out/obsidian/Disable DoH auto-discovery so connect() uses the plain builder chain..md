---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_conflict.py"
type: "rationale"
community: "Community 0"
location: "L42"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Disable DoH auto-discovery so connect() uses the plain builder chain.

## Connections
- [[PlatformConfig]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[_no_auto_discovery()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0