---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/environments/ssh.py"
type: "rationale"
community: "Community 4"
location: "L17"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_4
---

# Fail fast with a clear error when the SSH client is unavailable.

## Connections
- [[BaseEnvironment_1]] - `uses` [INFERRED]
- [[FileSyncManager]] - `uses` [INFERRED]
- [[_ensure_ssh_available()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_4