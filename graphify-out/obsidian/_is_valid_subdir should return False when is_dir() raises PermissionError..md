---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_subdirectory_hints.py"
type: "rationale"
community: "Community 2"
location: "L199"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_2
---

# _is_valid_subdir should return False when is_dir() raises PermissionError.

## Connections
- [[.test_is_valid_subdir_permission_error()]] - `rationale_for` [EXTRACTED]
- [[SubdirectoryHintTracker]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_2