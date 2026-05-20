---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_new_session.py"
type: "rationale"
community: "Community 2"
location: "L191"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Regression test for #2099: /new must zero all token counters.

## Connections
- [[SessionDB]] - `uses` [INFERRED]
- [[TodoStore]] - `uses` [INFERRED]
- [[test_new_session_resets_token_counters()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2