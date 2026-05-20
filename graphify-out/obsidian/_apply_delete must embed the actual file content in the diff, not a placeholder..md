---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_patch_parser.py"
type: "rationale"
community: "Community 11"
location: "L409"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_11
---

# _apply_delete must embed the actual file content in the diff, not a placeholder.

## Connections
- [[.test_delete_diff_contains_removed_lines()]] - `rationale_for` [EXTRACTED]
- [[OperationType]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_11