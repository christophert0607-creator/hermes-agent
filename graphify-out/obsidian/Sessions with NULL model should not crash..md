---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_insights.py"
type: "rationale"
community: "Community 1"
location: "L512"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# Sessions with NULL model should not crash.

## Connections
- [[.test_session_with_no_model()]] - `rationale_for` [EXTRACTED]
- [[InsightsEngine]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1