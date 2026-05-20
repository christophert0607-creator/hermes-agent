---
source_file: "/home/tsukii0607/.hermes/hermes-agent/run_agent.py"
type: "rationale"
community: "Community 2"
location: "L1964"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Spawn a background thread to review the conversation for memory/skill saves.

## Connections
- [[._spawn_background_review()]] - `rationale_for` [EXTRACTED]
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

#graphify/rationale #graphify/INFERRED #community/Community_2