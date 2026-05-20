---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_network_reconnect.py"
type: "rationale"
community: "Community 0"
location: "L41"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Disable DoH auto-discovery so connect() uses the plain builder chain.

## Connections
- [[PlatformConfig]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[_no_auto_discovery()_1]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0