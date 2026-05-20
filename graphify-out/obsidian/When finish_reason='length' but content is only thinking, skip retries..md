---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L2055"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# When finish_reason='length' but content is only thinking, skip retries.

## Connections
- [[.test_length_thinking_exhausted_skips_continuation()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2