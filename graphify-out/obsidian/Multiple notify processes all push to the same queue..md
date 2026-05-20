---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_notify_on_complete.py"
type: "rationale"
community: "Community 13"
location: "L160"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_13
---

# Multiple notify processes all push to the same queue.

## Connections
- [[.test_multiple_completions_queued()]] - `rationale_for` [EXTRACTED]
- [[ProcessRegistry]] - `uses` [INFERRED]
- [[ProcessSession]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_13