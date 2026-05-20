---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L3128"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Verify fallback to _client.is_closed when top-level is_closed is None.

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]
- [[test_is_openai_client_closed_falls_back_to_http_client()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2