---
source_file: "/home/tsukii0607/.hermes/hermes-agent/run_agent.py"
type: "rationale"
community: "Community 2"
location: "L1697"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Return True when a base URL targets OpenAI's native API.

## Connections
- [[._is_direct_openai_url()]] - `rationale_for` [EXTRACTED]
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