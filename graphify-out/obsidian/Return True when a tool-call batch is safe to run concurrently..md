---
source_file: "/home/tsukii0607/.hermes/hermes-agent/run_agent.py"
type: "rationale"
community: "Community 2"
location: "L268"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Return True when a tool-call batch is safe to run concurrently.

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
- [[_should_parallelize_tool_batch()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2