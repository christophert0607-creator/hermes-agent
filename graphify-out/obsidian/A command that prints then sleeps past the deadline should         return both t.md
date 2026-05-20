---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_terminal_timeout_output.py"
type: "rationale"
community: "Community 4"
location: "L10"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_4
---

# A command that prints then sleeps past the deadline should         return both t

## Connections
- [[.test_timeout_includes_partial_output()]] - `rationale_for` [EXTRACTED]
- [[LocalEnvironment]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_4