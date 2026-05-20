---
source_file: "/home/tsukii0607/.hermes/hermes-agent/run_agent.py"
type: "rationale"
community: "Community 2"
location: "L360"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Sanitize surrogate characters from all string content in a messages list.      W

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
- [[_sanitize_messages_surrogates()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2