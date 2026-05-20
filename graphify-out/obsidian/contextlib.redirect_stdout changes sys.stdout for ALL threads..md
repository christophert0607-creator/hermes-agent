---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_redirect_stdout_issue.py"
type: "rationale"
community: "Community 421"
location: "L20"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_421
---

# contextlib.redirect_stdout changes sys.stdout for ALL threads.

## Connections
- [[.test_redirect_stdout_affects_other_threads()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/EXTRACTED #community/Community_421