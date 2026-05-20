---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L475"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Non-Claude model should disable prompt caching.

## Connections
- [[.test_prompt_caching_non_claude()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2