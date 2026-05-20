---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L2081"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# When finish_reason='length' and content is None/empty, detect exhaustion.

## Connections
- [[.test_length_empty_content_detected_as_thinking_exhausted()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2