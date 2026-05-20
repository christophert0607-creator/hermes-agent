---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_insights.py"
type: "rationale"
community: "Community 1"
location: "L670"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# Zero days should return empty (nothing is in the future).

## Connections
- [[.test_zero_days()]] - `rationale_for` [EXTRACTED]
- [[InsightsEngine]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1