---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_unauthorized_dm_behavior.py"
type: "rationale"
community: "Community 0"
location: "L94"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# WHATSAPP_ALLOWED_USERS=* should act as allow-all wildcard.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_star_wildcard_in_allowlist_authorizes_any_user()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0