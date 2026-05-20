---
source_file: "/home/tsukii0607/.hermes/hermes-agent/run_agent.py"
type: "rationale"
community: "Community 2"
location: "L1758"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Detect a planning/ack message that should continue instead of ending the turn.

## Connections
- [[._looks_like_codex_intermediate_ack()]] - `rationale_for` [EXTRACTED]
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