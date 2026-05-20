---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_sql_injection.py"
type: "rationale"
community: "Community 1"
location: "L36"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_1
---

# Every column name listed in _SESSION_COLS must be a simple identifier.

## Connections
- [[InsightsEngine]] - `uses` [INFERRED]
- [[test_session_col_names_are_safe_identifiers()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/EXTRACTED #community/Community_1