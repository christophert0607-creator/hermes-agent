---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_unknown_command.py"
type: "rationale"
community: "Community 0"
location: "L108"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Telegram may send /foo_bar — same guard must trigger for underscored     command

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[test_unknown_slash_command_underscored_form_also_guarded()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0