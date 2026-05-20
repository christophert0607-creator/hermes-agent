---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_modal_sandbox_fixes.py"
type: "rationale"
community: "Community 4"
location: "L158"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_4
---

# SSH backend should NOT replace /home/ paths (they're valid remotely).

## Connections
- [[.test_ssh_preserves_home_paths()]] - `rationale_for` [EXTRACTED]
- [[ModalEnvironment]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_4