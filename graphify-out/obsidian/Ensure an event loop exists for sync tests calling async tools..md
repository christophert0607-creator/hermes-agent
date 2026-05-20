---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_mcp_serve.py"
type: "rationale"
community: "Community 25"
location: "L465"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_25
---

# Ensure an event loop exists for sync tests calling async tools.

## Connections
- [[EventBridge]] - `uses` [INFERRED]
- [[QueueEvent]] - `uses` [INFERRED]
- [[_event_loop()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_25