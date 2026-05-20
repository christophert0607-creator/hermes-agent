---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_matrix_mention.py"
type: "rationale"
community: "Community 63"
location: "L214"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_63
---

# A message that is only a mention should pass through as empty, not be dropped.

## Connections
- [[MatrixAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[test_bare_mention_passes_empty_string()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_63