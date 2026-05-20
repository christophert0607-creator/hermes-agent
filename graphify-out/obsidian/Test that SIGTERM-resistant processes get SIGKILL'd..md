---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_interrupt.py"
type: "rationale"
community: "Community 4"
location: "L165"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_4
---

# Test that SIGTERM-resistant processes get SIGKILL'd.

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[LocalEnvironment]] - `uses` [INFERRED]
- [[TestSIGKILLEscalation]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_4