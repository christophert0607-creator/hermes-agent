---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_860_dedup.py"
type: "rationale"
community: "Community 1"
location: "L101"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# Multiple _persist_session calls don't duplicate DB entries.

## Connections
- [[.test_persist_session_multiple_calls_no_duplication()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1