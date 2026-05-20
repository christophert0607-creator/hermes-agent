---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_matrix_mention.py"
type: "rationale"
community: "Community 63"
location: "L426"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_63
---

# Default (dm_mention_threads=false): DM with mention should NOT create a thread.

## Connections
- [[MatrixAdapter]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[test_dm_mention_thread_disabled_by_default()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_63