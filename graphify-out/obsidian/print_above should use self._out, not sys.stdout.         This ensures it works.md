---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_subagent_progress.py"
type: "rationale"
community: "Community 2"
location: "L52"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_2
---

# print_above should use self._out, not sys.stdout.         This ensures it works

## Connections
- [[.test_print_above_uses_captured_stdout()]] - `rationale_for` [EXTRACTED]
- [[KawaiiSpinner]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_2