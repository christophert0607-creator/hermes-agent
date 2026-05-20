---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_file_tools_live.py"
type: "rationale"
community: "Community 11"
location: "L384"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_11
---

# Paths like ~; rm -rf / must NOT execute shell commands.

## Connections
- [[.test_tilde_injection_blocked()]] - `rationale_for` [EXTRACTED]
- [[LocalEnvironment]] - `uses` [INFERRED]
- [[ShellFileOperations]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_11