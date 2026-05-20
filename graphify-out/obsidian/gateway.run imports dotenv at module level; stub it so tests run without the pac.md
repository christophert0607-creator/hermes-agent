---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_flush_memory_stale_guard.py"
type: "rationale"
community: "Community 2"
location: "L19"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# gateway.run imports dotenv at module level; stub it so tests run without the pac

## Connections
- [[GatewayRunner]] - `uses` [INFERRED]
- [[KawaiiSpinner]] - `uses` [INFERRED]
- [[_mock_dotenv()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2