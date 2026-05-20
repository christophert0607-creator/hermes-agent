---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_sql_injection.py"
type: "rationale"
community: "Community 1"
location: "L9"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_1
---

# _SESSION_COLS must not contain SQL injection vectors.

## Connections
- [[InsightsEngine]] - `uses` [INFERRED]
- [[test_session_cols_no_injection_chars()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/EXTRACTED #community/Community_1