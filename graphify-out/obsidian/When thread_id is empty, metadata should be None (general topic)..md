---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_background_process_notifications.py"
type: "rationale"
community: "Community 0"
location: "L228"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# When thread_id is empty, metadata should be None (general topic).

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[test_no_thread_id_sends_no_metadata()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0