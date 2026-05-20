---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_update_streaming.py"
type: "rationale"
community: "Community 0"
location: "L60"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Writes .update_prompt.json, reads .update_response, returns answer.

## Connections
- [[.test_writes_prompt_file_and_reads_response()]] - `rationale_for` [EXTRACTED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0