---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_update_streaming.py"
type: "rationale"
community: "Community 0"
location: "L173"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# When input_fn returns 'y', stash apply is attempted.

## Connections
- [[.test_input_fn_yes_proceeds_with_restore()]] - `rationale_for` [EXTRACTED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0