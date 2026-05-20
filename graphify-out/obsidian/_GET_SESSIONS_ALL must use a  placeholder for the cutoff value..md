---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_sql_injection.py"
type: "rationale"
community: "Community 1"
location: "L18"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_1
---

# _GET_SESSIONS_ALL must use a ? placeholder for the cutoff value.

## Connections
- [[InsightsEngine]] - `uses` [INFERRED]
- [[test_get_sessions_all_query_is_parameterized()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/EXTRACTED #community/Community_1