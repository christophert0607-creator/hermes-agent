---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/terminal_tool.py"
type: "rationale"
community: "Community 4"
location: "L1119"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_4
---

# Return True when PTY mode would break stdin-driven commands.      Some CLIs chan

## Connections
- [[DaytonaEnvironment]] - `uses` [INFERRED]
- [[DockerEnvironment]] - `uses` [INFERRED]
- [[LocalEnvironment]] - `uses` [INFERRED]
- [[ManagedModalEnvironment]] - `uses` [INFERRED]
- [[ModalEnvironment]] - `uses` [INFERRED]
- [[SSHEnvironment]] - `uses` [INFERRED]
- [[SingularityEnvironment]] - `uses` [INFERRED]
- [[_command_requires_pipe_stdin()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_4