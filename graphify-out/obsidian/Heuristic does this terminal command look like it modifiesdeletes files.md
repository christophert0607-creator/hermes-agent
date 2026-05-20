---
source_file: "/home/tsukii0607/.hermes/hermes-agent/run_agent.py"
type: "rationale"
community: "Community 2"
location: "L257"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Heuristic: does this terminal command look like it modifies/deletes files?

## Connections
- [[CheckpointManager]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]
- [[CopilotACPClient]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]
- [[HonchoClientConfig]] - `uses` [INFERRED]
- [[KawaiiSpinner]] - `uses` [INFERRED]
- [[MemoryManager]] - `uses` [INFERRED]
- [[MemoryStore_1]] - `uses` [INFERRED]
- [[SubdirectoryHintTracker]] - `uses` [INFERRED]
- [[TodoStore]] - `uses` [INFERRED]
- [[_is_destructive_command()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2