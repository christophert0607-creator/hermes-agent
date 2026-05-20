---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/terminal_tool.py"
type: "rationale"
community: "Community 4"
location: "L161"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_4
---

# Reject workdir values that don't look like a filesystem path.      Uses an allow

## Connections
- [[DaytonaEnvironment]] - `uses` [INFERRED]
- [[DockerEnvironment]] - `uses` [INFERRED]
- [[LocalEnvironment]] - `uses` [INFERRED]
- [[ManagedModalEnvironment]] - `uses` [INFERRED]
- [[ModalEnvironment]] - `uses` [INFERRED]
- [[SSHEnvironment]] - `uses` [INFERRED]
- [[SingularityEnvironment]] - `uses` [INFERRED]
- [[_validate_workdir()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_4