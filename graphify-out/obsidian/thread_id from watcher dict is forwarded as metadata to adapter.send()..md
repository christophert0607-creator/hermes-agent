---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_background_process_notifications.py"
type: "rationale"
community: "Community 0"
location: "L206"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# thread_id from watcher dict is forwarded as metadata to adapter.send().

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[test_thread_id_passed_to_send()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0