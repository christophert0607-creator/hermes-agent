---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/terminal_tool.py"
type: "rationale"
community: "Community 4"
location: "L1036"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_4
---

# Stop cleanup thread and shut down all remaining sandboxes on exit.

## Connections
- [[DaytonaEnvironment]] - `uses` [INFERRED]
- [[DockerEnvironment]] - `uses` [INFERRED]
- [[LocalEnvironment]] - `uses` [INFERRED]
- [[ManagedModalEnvironment]] - `uses` [INFERRED]
- [[ModalEnvironment]] - `uses` [INFERRED]
- [[SSHEnvironment]] - `uses` [INFERRED]
- [[SingularityEnvironment]] - `uses` [INFERRED]
- [[_atexit_cleanup()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_4