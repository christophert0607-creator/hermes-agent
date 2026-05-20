---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_modal_sandbox_fixes.py"
type: "rationale"
community: "Community 4"
location: "L177"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_4
---

# If modal.Sandbox.create doesn't have ephemeral_disk param, skip it.

## Connections
- [[.test_ephemeral_disk_skipped_when_unsupported()]] - `rationale_for` [EXTRACTED]
- [[ModalEnvironment]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_4