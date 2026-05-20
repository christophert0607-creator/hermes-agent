---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_413_compression.py"
type: "rationale"
community: "Community 1"
location: "L93"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_1
---

# A 413 error should call _compress_context and retry, not abort.

## Connections
- [[.test_413_triggers_compression()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_1