---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session_reset_notify.py"
type: "rationale"
community: "Community 0"
location: "L151"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Expired session with tokens → reset_had_activity=True.

## Connections
- [[.test_reset_had_activity_true_when_tokens_used()]] - `rationale_for` [EXTRACTED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionResetPolicy]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0