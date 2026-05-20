---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_sql_injection.py"
type: "rationale"
community: "Community 1"
location: "L27"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_1
---

# _GET_SESSIONS_WITH_SOURCE must use ? placeholders for both parameters.

## Connections
- [[InsightsEngine]] - `uses` [INFERRED]
- [[test_get_sessions_with_source_query_is_parameterized()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/EXTRACTED #community/Community_1