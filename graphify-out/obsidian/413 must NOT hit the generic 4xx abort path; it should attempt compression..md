---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_413_compression.py"
type: "rationale"
community: "Community 1"
location: "L123"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_1
---

# 413 must NOT hit the generic 4xx abort path; it should attempt compression.

## Connections
- [[.test_413_not_treated_as_generic_4xx()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_1